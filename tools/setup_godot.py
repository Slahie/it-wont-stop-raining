"""Install the project's verified Godot Windows x64 editor and Windows export templates."""
import hashlib
import os
import platform
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

RELEASE = "4.7.2-stable"
EDITOR = f"Godot_v{RELEASE}_win64.exe.zip"
TEMPLATES = f"Godot_v{RELEASE}_export_templates.tpz"
DIGESTS = {
    EDITOR: "731980f9608d61333e5baf54a2ef17210acc7a538446c0cb9969f002aca1e953",
    TEMPLATES: "f298490b8d44d934be425a5a65a51bf15f422428b229a06a6e11d9ffea248011",
}
BASE = f"https://github.com/godotengine/godot-builds/releases/download/{RELEASE}/"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fetch(cache, name):
    archive = cache / name
    if archive.exists():
        if digest(archive) != DIGESTS[name]:
            raise ValueError(f"Checksum mismatch in {archive}. Move it aside and retry.")
        return archive
    print(f"Downloading {name}", flush=True)
    with tempfile.NamedTemporaryFile(dir=cache, delete=False) as temp:
        tmp = Path(temp.name)
    try:
        with urllib.request.urlopen(BASE + name, timeout=120) as src, tmp.open("wb") as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
        if digest(tmp) != DIGESTS[name]:
            raise ValueError(f"Checksum mismatch for {name}")
        os.replace(tmp, archive)
    finally:
        tmp.unlink(missing_ok=True)
    return archive


def install_file(archive, entry, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with archive.open(entry) as src:
        if target.exists():
            if hashlib.file_digest(src, "sha256").hexdigest() != digest(target):
                raise ValueError(f"Existing file differs: {target}. Move it aside and retry.")
            return
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
            temp = Path(output.name)
            try:
                shutil.copyfileobj(src, output, 1024 * 1024)
            except BaseException:
                output.close()
                temp.unlink(missing_ok=True)
                raise
    try:
        temp.rename(target)
    finally:
        temp.unlink(missing_ok=True)


def main():
    if sys.platform != "win32" or platform.machine().lower() not in ("amd64", "x86_64") or sys.version_info < (3, 11):
        sys.exit("Use Windows x64 with Python 3.11 or newer.")
    root = Path(os.environ["LOCALAPPDATA"]) / "RainDev"
    cache = root / "downloads"
    cache.mkdir(parents=True, exist_ok=True)
    editor = root / "Godot" / RELEASE
    templates = Path(os.environ["APPDATA"]) / "Godot" / "export_templates" / "4.7.2.stable"
    with zipfile.ZipFile(fetch(cache, EDITOR)) as archive:
        for name in (f"Godot_v{RELEASE}_win64.exe", f"Godot_v{RELEASE}_win64_console.exe"):
            install_file(archive, name, editor / name)
    with zipfile.ZipFile(fetch(cache, TEMPLATES)) as archive:
        names = [name for name in archive.namelist() if name.startswith("templates/windows_") and "/" not in name[10:]]
        required = {f"templates/windows_{mode}_x86_64.exe" for mode in ("debug", "release")}
        if not required.issubset(names) or archive.read("templates/version.txt").strip() != b"4.7.2.stable":
            raise ValueError("Export template layout/version mismatch")
        for name in names + ["templates/version.txt"]:
            install_file(archive, name, templates / Path(name).name)
    print(f"Editor: {editor}\nWindows templates: {templates}\nVerified archive cache: {cache}")


if __name__ == "__main__":
    main()
