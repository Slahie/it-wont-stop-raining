# Technical architecture and persistence

**Workspace finding.** Preparation started in an empty directory without a game engine or existing implementation. **Pinned foundation.** Godot 4.7.2 stable, Forward+ desktop renderer, Jolt 3D, typed GDScript, native spatial shaders, text scenes/resources, glTF/GLB for art, Windows x64 export. Start with an ENet LAN peer and a loopback authority. The [phase 0.5 calibration](20_DEVELOPMENT_SETUP.md) covers the standard editor, matching templates and a local four-process exchange. Evaluate and pin the SteamNetworkingSockets adapter separately after a two-machine export test.

## Tradeoffs for this game

| Concern | Godot 4 | Unity 6 | Three.js/WebGPU + Electron |
| --- | --- | --- | --- |
| Ocean and buoyancy | Custom shared wave field, shader and fixed-step hull. Full control over art and query parity. All water work is ours. | HDRP water offers bands, foam and water queries. A scripted hull still needs query/render parity and tuned probes. HDRP cost needs testing on the floor GPU. | Programmable surface and buffer geometry suit the art. Supply physics loop, CPU samples and all shader integration. |
| Moving decks and networking | CharacterBody platform controls, Jolt and MultiplayerAPI/ENet provide a starting point. Implement deck frames, prediction and Steam adapter. | Rigidbody/controller, Netcode for GameObjects and profiler aid investigation. Transform sync alone cannot settle contact or predict a walking client. Requires Steam binding. | Select and integrate physics, character controller, protocol, Steam native bridge and editor diagnostics across multiple runtimes. |
| Construction, generation, assets | Modular scenes/resources, ArrayMesh and instancing suit authored hull sockets and baked procedural kits. Text resources review well in Git. | Prefabs, mesh APIs, importer and C# tooling are strong. Larger editor/project settings surface and potential merge conflicts. | Flexible procedural geometry and glTF workflow. Author our own sockets, validation, inspector, import presets and collision baking. |
| Debugging, iteration and delivery | Headless peers, native desktop export, debugger and profiler. Agent can diff textual scenes. Needs on-GPU render review. | Mature profiling and desktop export, strong C# workflows. Maintain editor, packages and platform/plugin compatibility. | Browser tools aid shader/JS iteration. Budget both Chromium and the native wrapper. Test WebGPU adapters, packaging and native ABI compatibility. |
| Licensing and maintenance | MIT engine with redistribution notices, separately licensed extensions/SDK. Small dependency surface if the custom ocean meets target. | Proprietary subscription and eligibility terms require release-time review. Package/version pinning matters. | MIT Three.js, separate wrapper, physics and Steam terms. Integration and long-term maintenance are the largest cost here. |

Research and official sources are recorded in [reference research](15_REFERENCE_RESEARCH.md) and the [source manifest](../references/source-manifest.md). Godot is the first candidate because it puts physics, desktop export, authority and editable scene assets in one project while leaving the ocean art under our control. M1 must pass matched CPU/GPU probes, deck drift, host + three clients, exported GPU frame budget and an exported transport smoke test. If a gate fails, isolate the failure, profile and test the [risk-register fallback](18_PERFORMANCE_AND_TECHNICAL_RISKS.md). Compare the same fixture in Unity if the blocker survives targeted fixes. Record evidence before any engine change.

## Runtime boundaries

Names below describe responsibilities. Avoid a scene-global script that simulates and renders everything. Pure data or commands cross system boundaries.

| Owner | Inputs → outputs and exclusive writes |
| --- | --- |
| Session and clock | Authenticated seat, tick, day and region subscriptions → command routing, snapshots and ordered events. Gate mutations at host tick boundaries. |
| Weather and ocean query | Seed, epoch, region, profile blend → water elevation/normal/velocity and wind fields. Host schedules hazard events with position and tick. |
| Rendering and VFX | Sample field, snapshot transforms, fill levels and event cues → materials, LOD, foam, wakes and local particles. |
| Hull physics | Mass properties, probe samples, throttle/helm → one rigid hull state, contacts and docking constraint. |
| Character and interaction | Input, hull pose and sweeps → frame-tagged movement and requests to use/grab. Host validates reach and lease. |
| Physics props | Stable prop ID, attachments, host contacts → awake snapshots, sleep state, grab/release transitions. |
| Construction | Module definitions, grid revision and approved ledger edit → layout, support graph, collision rebuild, mass/power changes. |
| Volume, inventory and economy | Source/receiver lots, inventory slots, recipes and command IDs → one host transaction across owners, immutable receipt and dirty volumes. |
| Tools and machinery | Definition, actor input, pressure and allocation → bounded transfer requests. Only the ledger commits goods. Automation schedules the same operations. |
| Research and progression | Receipt or objective event → shared unlocks, contract grants, next region eligibility. Issue each grant once. |
| World and narrative | Authored site, saved seed, world deltas and chapter flags → site population, route gates, radio queue and archive. |
| Presentation | Per-client settings, read-only views and results → UI, audio buses, feedback and input intent. |
| Persistence | Committed state and receipts → host campaign generations, migration and recovery. Player preferences stored locally. |

Use stable definition IDs independent of filenames and instance UUIDs independent of scene node paths. Definitions specify schema version, units, bounds, unlocks and in-game labels. Author region anchors and story keys explicitly. Keep geometry seeds and generator versions together. Runtime instances own mutable fills, repairs, cooldowns and attachment links. The equipment CSV is a design worksheet. Import or translate it only after its values and schema have been reviewed in M2.

## Simulation and saving

Run host authority at a proposed 60 Hz fixed step. Tick a coarse machinery scheduler at 5 Hz using elapsed simulation ticks and carried fractions. Snapshot after atomic commands complete. Local rendering interpolates independently. A sleeping region retains compact saved deltas. Restrict autonomous production to supported, loaded sources unless an explicit bounded catch-up rule is added. Saving and quitting pauses the campaign clock.

**Save envelope.** Store format version, campaign UUID, monotonic generation, tick, definition-set version, checksum and body length. Body contains boat ID and local modules, slot occupancy, tank lots, power/automation configuration, tool identity, currency/remainders, research, receipt journal, stable player ID ↔ inventory/cosmetics/last safe anchor, day/forecast, region seeds, salvaged flags, local water quantities, global eliminated mL, objective checkpoints, radio flags and permissions. Mark held props and leased controls with a recoverable resting anchor. Store no credentials, live peer handles or local hardware preferences in the campaign.

**Commit protocol.** Serialize a consistent committed tick. Write a new generation to a temporary file on the same volume, flush/close, verify length, checksum and schema, then atomically rename/replace using tested platform semantics. Keep at least the preceding known-good generation. If the current pointer or newest generation is invalid, scan and load the newest verified compatible generation. Use a single writer per campaign. Expensive transactions use a checksummed write-ahead receipt with the transaction delta before acknowledgment, or await a durable checkpoint. Replay only contiguous transactions newer than the checkpoint. Apply a transaction and its idempotency key together. Compact the journal only after a verified checkpoint covers it. Discard an incomplete trailing record. Ordinary continuous water and machine ticks can roll back together to the last durable checkpoint after a crash. Peers receive a new session epoch and fresh balances on recovery.

Checkpoint at berth/day/region changes, critical purchases and every 30 s provisionally. Migrate a copy through version steps and validate IDs, bounds, quantity conservation and references before switching generations. Keep the source for recovery. Unknown future schema opens read-only with a clear message. Restore a missing anchor to the berth and expose unresolved definition IDs for repair without silently consuming inventory. Verify disk-full, interrupted-write, prior-version load and reconnect cases in [QA](14_QUALITY_ASSURANCE.md).
