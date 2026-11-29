# Windows development setup

**Pinned toolchain.** Use standard Godot 4.7.2 stable, Windows x86_64, typed GDScript, Forward+ with Vulkan and Jolt 3D. The official maintenance release and Windows export package match. On this machine a separately launched Windows release calibration reported Forward+, Jolt configuration and the RX 9070 XT. Stability of the future moving boat remains an M1 measurement. [Official release](https://godotengine.org/download/archive/4.7.2-stable/) · [release assets](https://github.com/godotengine/godot-builds/releases/tag/4.7.2-stable)

## Fresh Windows machine

1. Install Git for Windows and 64-bit Python 3.11 or newer. Clone as described in the [README](../README.md). `python --version` and `git --version` should resolve in PowerShell. Start from the repository root.
2. Run the checked-in installer. It uses the Python standard library, official GitHub release URLs and pinned SHA-256 digests for both archives. It verifies each archive before extracting, installs per user, checks existing files and leaves other versions in place. Allow roughly 2.5 GiB for archives and installed Windows files, plus temporary export space. The archive cache is reusable offline. No admin account, PATH change, .NET SDK, compiler or Steam account is needed for these checks.
3. Exercise the native editor, exporter and four-process ENet transport. The graphical checks require a logged-in Windows desktop and a Vulkan-capable driver. Each test prints an evidence directory. Headless mode alone cannot produce a visual pass.

```powershell
python tools/setup_godot.py
$editor = Join-Path $env:LOCALAPPDATA 'RainDev\Godot\4.7.2-stable\Godot_v4.7.2-stable_win64_console.exe'
& $editor --version
python tools/check_toolchain.py
python tools/check_peers.py
```

Expected engine identifier is `4.7.2.stable.official.ed1daf0bf`. The editor lives next to its console wrapper. Templates go under `%APPDATA%\Godot\export_templates\4.7.2.stable`. The installer selects the Windows binaries from the matching standard TPZ. Cache lives in `%LOCALAPPDATA%\RainDev\downloads`. Keep archive and binary files outside Git. Re-running the installer verifies existing files. If a cached archive fails verification, move that named archive aside and run again.

| Official archive | SHA-256 used by the installer |
| --- | --- |
| Godot_v4.7.2-stable_win64.exe.zip | `731980f9608d61333e5baf54a2ef17210acc7a538446c0cb9969f002aca1e953` |
| Godot_v4.7.2-stable_export_templates.tpz | `f298490b8d44d934be425a5a65a51bf15f422428b229a06a6e11d9ffea248011` |

**Image comparison.** This workstation has Pillow 12.3.0. On a fresh machine, install that optional wheel in an isolated environment when running the comparison tool. The engine smoke and ENet checks use only the standard library.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: Pillow==12.3.0
.\.venv\Scripts\python.exe tools/compare_frames.py --help
```

**Blender.** The existing Blender 5.1.1 exported a valid glTF 2.0 binary from a factory-startup scene in background mode. On other machines obtain the official Windows x64 5.1.1 installer/ZIP from Blender's archive. Use the executable under its installed or extracted folder. Prefer interchange GLB assets with meter-scale verification so runtime development does not depend on Blender being on PATH. [Official distribution](https://download.blender.org/release/Blender5.1/)

```powershell
$blender = Join-Path $env:ProgramFiles 'Blender Foundation\Blender 5.1\blender.exe'
& $blender --version
& $blender --background --factory-startup --disable-autoexec --python-expr "import bpy; print(bpy.app.version_string)"
```

## Workstation baseline, 2026-11-28

| Item | Observed version / path or discovery command |
| --- | --- |
| OS, CPU, RAM | Windows 11 Home x64 build 26200, Ryzen 7 9700X (8 cores / 16 threads), 31.1 GiB RAM visible. Inspect with `Get-CimInstance Win32_OperatingSystem` and `Get-CimInstance Win32_Processor`. |
| GPU | Discrete AMD Radeon RX 9070 XT, Windows driver 32.0.32029.2010. Forward+ selected it as Vulkan device 0. An integrated Radeon and virtual adapter are also enumerated. Recheck actual renderer in gpu.log on every machine. |
| Git / Python | Git 2.54.0.windows.1 at `%ProgramFiles%\Git\cmd\git.exe`. Python 3.14.4 at `C:\Python314\python.exe`. Pillow 12.3.0. |
| Optional MCP runtimes | Node 26.13.0 and npm 11.20.0 in `%ProgramFiles%\nodejs`; uv 0.11.11 under `%USERPROFILE%\.local\bin`. Verify with `node --version`, `npm.cmd --version`, `uv --version`. |
| Agent clients | Claude Code 2.1.306 under `%USERPROFILE%\.local\bin\claude.exe`. Codex CLI 0.171.0-alpha.13.2 in the OpenAI VS Code extension bin directory. Use `Get-Command claude,codex` as the extension path changes. Both clients expose MCP registration help. Model availability is account-specific. |
| Native calibration | Four 320×180 PNGs, ordinary headless startup, scripted input/property sample, Windows x64 release EXE plus PCK, and a hardware-rendered release launch passed. Unique temporary folders contain log files and captured images. |
| Network | A single machine ran one ENet host plus three independent clients directly and through profiles B/C. Reliable markers returned to all three seats. A separate blackout test dropped traffic and resumed. This checks the transport and QA apparatus. |

The current machine exceeds both proposed game benchmark profiles. Use actual reference/floor machines for performance sign-off. Steam partner access, two entitled accounts, a compatible native Steam peer, testing on another physical machine, and game-specific QA scenarios remain outstanding. Live MCP activation is optional and documented in the [three-way evaluation](../references/godot-mcp-review.md).
