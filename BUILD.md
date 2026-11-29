# From a clean clone to the first playable

## Preparation boundary

Phase 0.5 prepared the Windows toolchain and QA utilities. The game has no runtime entry point yet. On a fresh Windows clone, run the following from the root. The checks use disposable projects outside the workspace.

```powershell
python tools/setup_godot.py
python tools/check_toolchain.py
python tools/check_peers.py
```

Use the [installation paths and hashes](docs/20_DEVELOPMENT_SETUP.md), [visual and network test commands](docs/21_VISUAL_TESTING.md), [Godot implementation references](references/godot-implementation-notes.md) and [approved concept index](references/concepts/README.md). A new **Build this** instruction opens M1.

## Before work on a visual system

Open the applicable concept PNGs in an image viewer before blockout, shaders, models or lighting work. Log which images and visible cues guided the feature. Use the actual game captures for visual acceptance. Build to the written specs and treat the ship boards as examples of what players can build. [Art bible](docs/07_ART_DIRECTION.md) · [Concept index](references/concepts/README.md) · [Capture views](references/visual-board.md)

| Work | Inspect first |
| --- | --- |
| M1 water, storm, flooded house and first-person tools | [Bucket Against the Endless Storm](references/concepts/ocean-weather/Bucket%20Against%20the%20Endless%20Storm.png) and [Storm-Flooded Neighborhood at Midnight](references/concepts/flooded-environments/Storm-Flooded%20Neighborhood%20at%20Midnight.png) for waves, rain, warm windows and navigation silhouettes. [Walter](references/concepts/walter/Walter%20Puddles%20Character%20Concept%20Sheet.png) for tool handling and rainwear. |
| M1 hull and deck | [Weathered Starter Skiff](references/concepts/boat-stages/Weathered%20Starter%20Skiff%20Concept%20Board.png) for boat proportion, decking, freeboard and wear. |
| Modular construction, cabins and industrial systems | [Midgame boat](references/concepts/boat-stages/Tier%203%20Midgame%20Boat%20Concept%20Board.png) and [The Godkiller](references/concepts/boat-stages/The%20Godkiller_%20Endgame%20Extraction%20Vessel.png) for accessible bays, stairs, machinery scale and interior light. Validate the art on more than one viable player layout. |
| Finale | [God of Rain](references/concepts/god-of-rain/God%20of%20Rain_%20Final%20Boss%20Concept%20Board.png) for storm-body silhouette, water sheeting and scale. Follow the scripted finale in the Heavens. |

## First authorized implementation session

Fable with Ultracode is recommended for the first architecture and integration problem. The steps below define M1's technical sequence across sessions. Build the rendering architecture, shared CPU/GPU wave evaluation, ocean shader, buoyancy, deck-relative motion and synchronization in independently testable units. Reassess effort before each substantial task. When the next unit can meet the quality bar on standard Fable, Opus or Codex, preserve the tested work, update project state, issue the **MODEL HANDOFF READY** report and stop. All milestone tests still apply. [First M1 task and paste-ready prompt](PROJECT_STATE.md#first-m1-task) · [Handoff protocol](docs/19_AI_DEVELOPMENT_WORKFLOW.md)

1. Sync using the [repository workflow](README.md). Inspect files, branch status and recent history. Read the [agent entry point](AGENTS.md). Use the first outstanding gate in the [roadmap](docs/13_DEVELOPMENT_ROADMAP.md) and inspect the relevant concept images using the table above.
2. Reuse the pinned Godot 4.7.2 standard editor and matching templates. Check calibration once per machine and after driver/toolchain changes. Create the game project only when authorized. Use `game/` as the proposed project root so tooling and references stay outside the distributable project. Preserve the [architecture](docs/08_TECHNICAL_ARCHITECTURE.md) and record tested deviations in [decisions](docs/16_DESIGN_DECISIONS.md).
3. Establish a meter-scale, fixed-tick test scene and an authority process with loopback and LAN peers. Give the host clock, input stream and snapshot stream explicit interfaces. Get a second process observing a timestamped hull before polishing art. Define a deterministic wave query shared by CPU and shader.
4. Fit the rowboat, probes, rudder, deck contacts and player reference-frame transitions. Reproduce deck walking and jump-to-dock under latency before adding cargo. Record the first failed repro as a regression fixture. Implement the test sequences in [water](docs/06_WATER_AND_SAILING.md) and [networking](docs/17_MULTIPLAYER.md).
5. Dress one flooded house, the working bucket and a localized water volume. Add storm transition, hull and bucket audio, and the four [visual review views](references/visual-board.md). Connect two through four players including a late join. Measure the complete scene in a release export.
6. Run the M1 gates in [QA](docs/14_QUALITY_ASSURANCE.md). Archive evidence with build revision, hardware and network profile. Resolve failures. Update this file with exact launch, headless test, multiplayer, export and graphics capture commands. Update state and decisions before opening M2.

## Build order after the foundation

| Gate | Deliverable | Dependency that must already work |
| --- | --- | --- |
| M2 | Extraction, sale, purchase, inventory, storage, day and loadable transaction checkpoint | Shared world and moving boat |
| M3 | Modular decks, power, machines, automation, durable saves and simultaneous edits | Atomic host ledger |
| M4 | Authored regions, route transitions, radio and forgiving countdown | Persistent boat and stable IDs |
| M5 | Industrial throughput, large ship, weather collection and ascent | Region progression and construction limits |
| M6 | God of Rain, last drop, kitchen epilogue and continued sailing | Ship capabilities and recoverable campaign state |
| M7 | Steam invites and recovery, release export, accessibility, balance and performance sign-off | Solo and four-player complete campaigns |

Use the per-milestone tasks and exit conditions in the [roadmap](docs/13_DEVELOPMENT_ROADMAP.md). A locally passing LAN test is a prerequisite for Steam transport trials. Real Steam account/app access is needed for the invite gate. Record the distinction in the handoff.
