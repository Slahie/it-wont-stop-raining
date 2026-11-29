# From a clean clone to the first playable

## Preparation boundary

At milestone 0 the repository consists of specifications, planning data and research. Git and a text editor suffice to read it. There is no runtime entry point, dependency installation or game build command. [Project state](PROJECT_STATE.md) records the last verified state. A new **Build this** instruction opens milestone 1.

## First authorized implementation session

1. Sync using the [repository workflow](README.md). Inspect files, branch status and recent history. Read the [agent entry point](AGENTS.md). Use the first outstanding gate in the [roadmap](docs/13_DEVELOPMENT_ROADMAP.md).
2. Check the [engine tradeoff](docs/08_TECHNICAL_ARCHITECTURE.md) and [decision log](docs/16_DESIGN_DECISIONS.md). Select a supported stable Godot 4 patch and matching standard editor/export templates for Windows x64. Record exact version, physics backend, renderer, source and checksum before relying on it. Reuse an installed match when possible. Test the editor, headless peer launch and exported window on the target machine. Capture reproducible commands here once they work.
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
