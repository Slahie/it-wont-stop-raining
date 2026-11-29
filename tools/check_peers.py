"""Verify one Godot ENet host and three clients locally. Each client sends a unique test marker."""
import argparse
import os
import subprocess
import tempfile
import time
from contextlib import ExitStack
from pathlib import Path

from setup_godot import RELEASE

PROBE = """extends SceneTree
var peer := ENetMultiplayerPeer.new()
var mode: String
var received := {}
var sent := false

func _initialize() -> void:
    var args := OS.get_cmdline_user_args()
    mode = args[0]
    var port := int(args[1])
    var err: Error
    if mode == "host":
        peer.set_bind_ip("127.0.0.1")
        err = peer.create_server(port, 3)
    else:
        err = peer.create_client("127.0.0.1", port)
    if err != OK:
        quit(2)
        return
    print("PROBE_READY ", mode)

func _process(_delta: float) -> bool:
    peer.poll()
    if mode != "host" and not sent and peer.get_connection_status() == MultiplayerPeer.CONNECTION_CONNECTED:
        peer.set_target_peer(1)
        peer.transfer_mode = MultiplayerPeer.TRANSFER_MODE_RELIABLE
        sent = peer.put_packet(mode.to_utf8_buffer()) == OK
    while peer.get_available_packet_count() > 0:
        var sender := peer.get_packet_peer()
        var message := peer.get_packet().get_string_from_utf8()
        if mode == "host" and message in ["seat1", "seat2", "seat3"]:
            received[sender] = message
            peer.set_target_peer(sender)
            peer.put_packet(("ok-" + message).to_utf8_buffer())
            peer.host.flush()
            if received.size() == 3:
                print("PROBE_PASS host ", received.values())
        elif mode != "host" and sender == 1 and message == "ok-" + mode:
            print("PROBE_PASS ", mode)
            return true
    return false
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host-port", type=int, default=24567)
    parser.add_argument("--relay-first-port", type=int, help="First of three already-running loopback relays")
    args = parser.parse_args()
    editor = Path(os.environ["LOCALAPPDATA"]) / "RainDev" / "Godot" / RELEASE / f"Godot_v{RELEASE}_win64.exe"
    evidence = Path(tempfile.mkdtemp(prefix="rain-enet-evidence-"))
    print(f"ENet evidence: {evidence}", flush=True)
    with tempfile.TemporaryDirectory(prefix="rain-enet-project-") as d, ExitStack() as stack:
        project = Path(d)
        (project / "project.godot").write_text('config_version=5\n[application]\nconfig/name="ENet Probe"\n')
        (project / "probe.gd").write_text(PROBE, encoding="utf-8")

        def launch(role, port):
            log = evidence / (role + ".log")
            log.touch()
            proc = subprocess.Popen([editor, "--headless", "--path", project, "--script",
                                     "res://probe.gd", "--log-file", log, "--", role, str(port)],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            stack.callback(stop, proc)
            return proc, log

        host, log = launch("host", args.host_port)
        deadline = time.monotonic() + 15
        while "PROBE_READY host" not in log.read_text(errors="replace"):
            if host.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError(f"Host failed to bind. See {log}")
            time.sleep(0.05)
        seats = []
        for i in range(3):
            port = args.host_port if args.relay_first_port is None else args.relay_first_port + i
            seats.append(launch("seat" + str(i + 1), port))
        for i, (proc, log) in enumerate(seats, 1):
            if proc.wait(timeout=25) != 0 or f"PROBE_PASS seat{i}" not in log.read_text(errors="replace"):
                raise RuntimeError(f"Seat {i} failed. See {log}")
        if "PROBE_PASS host" not in (evidence / "host.log").read_text(errors="replace"):
            raise RuntimeError("Host did not observe three distinct peers")
    print("PASS: three distinct clients exchanged reliable packets with the host")


def stop(proc):
    if proc.poll() is None:
        proc.kill()
    proc.wait(timeout=10)


if __name__ == "__main__":
    main()
