# Visual testing and M1 automation

## Available immediately

From the repository root, run the calibration and four-process peer checks in [development setup](20_DEVELOPMENT_SETUP.md). Calibration produces a headless import, PNG sequence, input/property trace and Windows release log in a unique temporary evidence directory. Open a PNG at actual size. The orange reference patch, green mesh and gray field are three visibly different surfaces. Each run prints its evidence path. A deterministic comparison should accept matched frames and reject a changed treatment. The native workflow runs through the same shell for Fable, Opus and Codex.

For a clean clone with a trusted M1 scene, set these variables in PowerShell. `$game` is the directory containing the future project.godot. Files in `$out` stay outside the game and its export.

```powershell
$editor = Join-Path $env:LOCALAPPDATA 'RainDev\Godot\4.7.2-stable\Godot_v4.7.2-stable_win64_console.exe'
$game = (Resolve-Path './game').Path
$observer = (Resolve-Path './tools/observe_scene.gd').Path
$out = (New-Item -ItemType Directory -Path (Join-Path $env:TEMP ("rain-m1-" + [guid]::NewGuid()))).FullName
& $editor --headless --path $game --import
```

### Observe a scene, drive input and capture pixels

1. Start at a fixed camera anchor, boat pose, scenario seed and tick. Supply the M1 entry point through the plan's optional `scene` field, e.g. `res://qa/house.tscn`, or use the project's configured main scene. For the calibration use its built-in plan. For a game run, map each step to an existing input action and node/property. The read path is relative to the active scene root.
2. Example plan for a future M1 camera node named `HelmCamera`. Change names to match the real scene. The native observer injects ordinary input events, waits the specified number of physics-frame boundaries, samples named properties and emits `RAIN_OBSERVATION` JSON. A missing action, node or property fails the run. A gameplay scenario that changes the active root needs its next step to target the new root.
3. Capture consecutive rendered frames with the real graphics backend. Inspect the before/after pair and a slow pan. Match the [shot board](../references/visual-board.md) and compare the target frame index against an approved baseline. Archive the plan, seed, camera transform, preset, renderer, resolution and build revision with the chosen frames.

```powershell
$plan = Join-Path $out 'plan.json'
'{"steps":[{"press":["move_forward"],"frames":30,"read":[{"node":"HelmCamera","property":"global_position"}]},{"release":["move_forward"],"frames":30}]}' | Set-Content -Encoding ASCII $plan
& $editor --path $game --rendering-method forward_plus --rendering-driver vulkan --resolution 1280x720 --script $observer --write-movie (Join-Path $out 'helm.png') --fixed-fps 30 --log-file (Join-Path $out 'observer.log') -- $plan
if ($LASTEXITCODE -ne 0) { throw 'Observation failed. Inspect observer.log.' }
```

For logs and properties alone add `--headless` and omit the movie/render arguments. For unmodified normal startup, omit `--script` and the plan, and bound the recording with `--quit-after 120`. An ordinary play session and the observer-driven scene should agree. Use per-peer game telemetry for authoritative network ticks. The observer counter measures elapsed test physics frames.

```powershell
python tools/compare_frames.py $baseline $candidate --diff (Join-Path $out 'difference.png')
```

Set both image variables to full PNG paths first. Default comparison flags a pixel if any RGB channel differs by more than 8/255 and fails above 1% changed pixels. These are initial same-machine screening thresholds. Keep seed, timing, camera, GPU/driver and image size fixed. For cross-GPU or stochastic storms, examine a matched region, the original images and a short clip before changing an approved baseline. Check input lag, oscillation, silhouettes and comfort in motion. A low diff cannot clear Q01 by itself.

### Network and numeric checks

- Start one listen host plus three separate game processes. Give each seat its own alias, log path and preferences/save sandbox. At M1 expose host/port/profile/seed via arguments after `--` and log the actual bound endpoint. The current [peer check](../tools/check_peers.py) already launches this topology for transport alone. Use [Q01–Q07 and the profile matrix](14_QUALITY_ASSURANCE.md) for game behavior.
- To exercise ENet now, run `python tools/loopback_net.py --profile C` in one terminal. Run `python tools/check_peers.py --relay-first-port 24571` in another. Stop the relay with Ctrl+C. Game host binds loopback port 24567. The three clients each connect to one port from 24571 through 24573. Each endpoint has a separate stable identity toward the host. All traffic stays on the local machine. Omit the relay for profile A. Profile B applies 30 ms ±10 ms each way and 0.5% per-datagram loss; C uses 60 ms ±25 ms and 2%. D adds a blackout at 30 s. Use separate runs with `--blackout-for 5` and `--blackout-for 30`. Capture achieved RTT/loss from ENet and relay counters. Scheduling jitter and retransmission affect observed values.
- On one authoritative tick record hull pose, support epoch, local foot coordinates, unacknowledged inputs, estimated server tick, CPU probe height and independent sampled GPU surface position. Join traces by actor, epoch and tick. Sample at least 100 positions per weather preset, across ring boundaries and recenter events. Do 60 s idle turns, 100 transfers to dock, late join during yaw and simultaneous withdrawal of the last liter. Use the existing numerical gates in Q02–Q06. Reject missing samples and stale-epoch matches.
- Use the normal release export at real-time speed for performance. Warm up 30 s, then collect three 120 s runs. Timestamp each presented/processed frame and fixed step with a monotonic clock. Save raw CSV and report nearest-rank p95/p99, cold hitches and bytes/s per peer. Use Godot's profiler/GPU timings or a platform capture to separate render and host cost. Fixed-fps movie capture changes timing. Do not use its duration as an FPS result. [Hardware budgets](18_PERFORMANCE_AND_TECHNICAL_RISKS.md)
- Export after importing resources. Run `& $editor --headless --path $game --export-release 'Windows Desktop' (Join-Path $out 'Rain.exe')` against a tracked Windows x64 preset. Launch from outside the editor. Check the PCK accompanies the EXE, fixture starts, inputs work, expected receiver changes once and the log has no errors. Repeat on a second machine without the editor once gameplay exists. Never export developer bridge files, temporary evidence or private SDK inputs.

### Optional Windows frame-time capture

When a Windows game build exists, an available PresentMon console binary can capture the main window's presentation intervals externally. Its flags below were checked against upstream documentation. PresentMon was not installed or run in phase 0.5. Set `$presentMon` to the reviewed executable and `$gamePid` to the release process ID. Start the representative storm route before the delay ends. For each run, select the game's main swap chain, remove an initial zero-duration sample and sort the positive intervals. Report the entries at indices ceil(0.95 × N) − 1 and ceil(0.99 × N) − 1, in milliseconds. Record host physics timings separately. [PresentMon console reference](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md)

```powershell
& $presentMon --process_id $gamePid --delay 30 --timed 120 --terminate_after_timed --v1_metrics --output_file (Join-Path $out 'frame-times.csv')
```

**Remaining M1 evidence.** Actual A–D gameplay frames, moving decks, independent CPU/GPU samples, four-player state convergence, real frame percentiles, clean second-machine export and Steam tests require the game or additional hardware/accounts. See [MCP evaluation](../references/godot-mcp-review.md) for optional live inspection.
