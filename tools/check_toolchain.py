"""Exercise the pinned editor, GPU capture and Windows export with a disposable calibration card."""
import json
import os
import struct
import subprocess
import tempfile
from pathlib import Path

from setup_godot import RELEASE

EDITOR_NAME = f"Godot_v{RELEASE}_win64_console.exe"
PROJECT = """config_version=5
[application]
config/name="Rain Toolchain Calibration"
run/main_scene="res://card.tscn"
[display]
window/size/viewport_width=320
window/size/viewport_height=180
[physics]
3d/physics_engine="Jolt Physics"
[rendering]
renderer/rendering_method="forward_plus"
"""
CARD = """[gd_scene load_steps=4 format=3]
[ext_resource type="Script" path="res://report.gd" id="1"]
[sub_resource type="StandardMaterial3D" id="paint"]
shading_mode = 0
albedo_color = Color(0.12, 0.62, 0.48, 1)
[sub_resource type="BoxMesh" id="mesh"]
material = SubResource("paint")
[node name="Calibration" type="Node3D"]
script = ExtResource("1")
[node name="Camera" type="Camera3D" parent="."]
position = Vector3(0, 0, 3)
current = true
[node name="Swatch" type="MeshInstance3D" parent="."]
rotation = Vector3(0.2, 0.4, 0)
mesh = SubResource("mesh")
[node name="Reference" type="ColorRect" parent="."]
offset_left = 8.0
offset_top = 8.0
offset_right = 40.0
offset_bottom = 32.0
color = Color(1, 0.5, 0.1, 1)
"""
REPORT = """extends Node3D
func _ready() -> void:
    print("RAIN_CALIBRATION ", RenderingServer.get_current_rendering_method(), " / ", ProjectSettings.get_setting("physics/3d/physics_engine"), " / ", RenderingServer.get_video_adapter_name())
"""
PRESET = """[preset.0]
name="Windows Desktop"
platform="Windows Desktop"
runnable=true
export_filter="all_resources"
include_filter=""
exclude_filter=""
[preset.0.options]
binary_format/architecture="x86_64"
binary_format/embed_pck=false
application/modify_resources=false
"""


def run(args, log_name, project, out, env):
    result = subprocess.run([str(arg) for arg in args], cwd=project, env=env,
                            capture_output=True, timeout=180)
    data = result.stdout + result.stderr
    (out / log_name).write_bytes(data)
    log = data.decode("utf-8", errors="replace")
    if result.returncode or any("ERROR:" in line for line in log.splitlines()):
        raise RuntimeError(f"{log_name} failed. See {out / log_name}\n{log[-1500:]}")
    return log


def main():
    editor = Path(os.environ["LOCALAPPDATA"]) / "RainDev" / "Godot" / RELEASE / EDITOR_NAME
    out = Path(tempfile.mkdtemp(prefix="rain-toolchain-evidence-"))
    print(f"Calibration evidence: {out}", flush=True)
    allowed = {"SYSTEMROOT", "WINDIR", "TEMP", "TMP", "USERPROFILE", "APPDATA",
               "LOCALAPPDATA", "PATH", "COMSPEC", "PATHEXT", "SYSTEMDRIVE",
               "PROCESSOR_ARCHITECTURE", "PROGRAMDATA", "PROGRAMFILES", "PROGRAMFILES(X86)"}
    env = {k: v for k, v in os.environ.items() if k.upper() in allowed}
    with tempfile.TemporaryDirectory(prefix="rain-calibration-project-") as folder:
        project = Path(folder)
        for name, content in (("project.godot", PROJECT), ("card.tscn", CARD),
                              ("report.gd", REPORT), ("export_presets.cfg", PRESET)):
            (project / name).write_text(content, encoding="utf-8")
        version = run([editor, "--version"], "version.log", project, out, env).strip()
        if not version.startswith("4.7.2.stable.official."):
            raise RuntimeError(f"Unexpected editor {version}")
        run([editor, "--headless", "--path", project, "--import"], "import.log", project, out, env)
        common = ["--path", project, "--audio-driver", "Dummy"]
        headless = run([editor, "--headless", *common, "--quit-after", "3"], "headless.log", project, out, env)
        if "RAIN_CALIBRATION" not in headless:
            raise RuntimeError("Headless scene failed to start")
        plan = out / "plan.json"
        plan.write_text(json.dumps({"steps": [
            {"press": ["ui_accept"], "frames": 3, "sample_actions": ["ui_accept"],
             "read": [{"node": "Reference", "property": "offset_left"}]},
            {"release": ["ui_accept"], "frames": 2, "sample_actions": ["ui_accept"]},
        ]}), encoding="utf-8")
        observer = Path(__file__).with_name("observe_scene.gd").resolve()
        trace = run([editor, "--headless", *common, "--script", observer, "--", plan],
                    "observation.log", project, out, env)
        samples = [json.loads(line.split("RAIN_OBSERVATION ", 1)[1]) for line in trace.splitlines()
                   if line.startswith("RAIN_OBSERVATION ")]
        if (len(samples) != 2 or samples[0]["pressed"] != ["ui_accept"] or samples[1]["pressed"]
                or float(samples[0]["values"]["Reference.offset_left"]) != 8):
            raise RuntimeError(f"Input/property playback mismatch. See {out / 'observation.log'}")
        capture = run([editor, *common, "--rendering-method", "forward_plus", "--rendering-driver",
                       "vulkan", "--write-movie", out / "card.png", "--fixed-fps", "30",
                       "--quit-after", "4"], "gpu.log", project, out, env)
        frames = sorted(out.glob("card*.png"))
        if len(frames) != 4 or "RAIN_CALIBRATION forward_plus / Jolt Physics" not in capture:
            raise RuntimeError("Expected four rendered Forward+ frames and the Jolt project configuration")
        for frame in frames:
            header = frame.read_bytes()[:24]
            if header[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", header[16:24]) != (320, 180):
                raise RuntimeError(f"Invalid calibration image: {frame}")
        playback = run([editor, *common, "--script", observer, "--rendering-driver", "vulkan",
                        "--write-movie", out / "replay.png", "--fixed-fps", "30", "--", plan],
                       "rendered-observation.log", project, out, env)
        if "RAIN_OBSERVATION" not in playback or not any(out.glob("replay*.png")):
            raise RuntimeError("Rendered input replay did not produce a trace and PNG")
        export = project / "build"
        export.mkdir()
        executable = export / "Calibration.exe"
        run([editor, "--headless", "--path", project, "--export-release", "Windows Desktop",
             executable], "export.log", project, out, env)
        if not executable.is_file() or not executable.with_suffix(".pck").is_file():
            raise RuntimeError("Missing Windows executable or resource pack")
        runtime_log = out / "release-runtime.log"
        run([executable, "--audio-driver", "Dummy", "--rendering-driver", "vulkan",
             "--log-file", runtime_log, "--quit-after", "5"], "release-process.log", project, out, env)
        stamp = next((line for line in runtime_log.read_text(encoding="utf-8").splitlines()
                      if "RAIN_CALIBRATION forward_plus / Jolt Physics" in line), None)
        if not stamp:
            raise RuntimeError("Exported window did not reach the calibration scene")
        result = {"editor": version, "release_observation": stamp, "png_frames": len(frames),
                  "frame_size": [320, 180], "export_exe_bytes": executable.stat().st_size}
        (out / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
