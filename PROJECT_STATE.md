# Project state

Updated 2026-11-28. **Preparation complete.** The first implementation milestone is **M1 · Ocean, sailing and multiplayer technical foundation**. The owner's next “Build this” instruction starts the scoped task below. [Build sequence](BUILD.md)

| Area | Last known state |
| --- | --- |
| Workspace | Design blueprint, two readiness guides, QA tools, licensing research and original concept briefs. There is no game project in the workspace. |
| Gameplay implementation | Not started. No playable feature, executable, engine installation or runtime dependencies were produced during M0. |
| Completed planning | Design and story, six regional identities, six tool tiers, five boat refits, water ledger, wave model, authority model, save recovery, campaign finale, milestone gates and QA procedures. |
| Architecture | Godot 4.7.2 standard and Windows templates pinned. Forward+/Vulkan export tested with Jolt selected. Listen-host gameplay, deck frames and hybrid water still need M1 evidence. [Architecture](docs/08_TECHNICAL_ARCHITECTURE.md) · [network contract](docs/17_MULTIPLAYER.md) |
| Last verified game build / tests | None. Gameplay, rendering, save migration and campaign tests await implementation. |
| Multiplayer and performance | One Godot ENet host and three client processes exchanged reliable markers directly and through B/C relays on one PC. Calibration export ran on RX 9070 XT. Deck drift, wave parity, game performance and Steam remain open. [Risk register](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md) |
| Bugs / placeholders | No game build to triage. Seven owner-approved visual references are available. Additional studies and game assets are pending. Numerical tables and hardware targets remain provisional. [Concept index](references/concepts/README.md) |
| Repository | Public GitHub origin under Slahie, integration branch main. See [multi-machine instructions](README.md). History and exact commits are available through Git. |

## Resume at the helm

1. Read [agent instructions](AGENTS.md), [roadmap](docs/13_DEVELOPMENT_ROADMAP.md) and [decision log](docs/16_DESIGN_DECISIONS.md). Preserve the M1 scope.
2. Reuse the [pinned editor and templates](docs/20_DEVELOPMENT_SETUP.md). Follow the [M1 QA runbook](docs/21_VISUAL_TESTING.md) and [source notes](references/godot-implementation-notes.md). Open the relevant [approved images](references/concepts/README.md) before blocking out a visual feature.
3. Start with the host tick, shared wave query and hull snapshot. Later increments cover buoyancy, deck-relative motion and synchronization, then the house, storm and bucket. Reassess the model and reasoning mode at each tested boundary.
4. Use [QA cards Q01–Q07](docs/14_QUALITY_ASSURANCE.md), the [capture board](references/visual-board.md) and [hardware budgets](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md). Keep early failures reproducible.

## First M1 task

**M1 host tick, shared waves and hull snapshots.** Recommended next model is Fable at high reasoning effort with Ultracode for this first architecture and integration unit, where available. Reassess when the interfaces are proven. At every handoff record test commands and results, open issues, changed paths, decisions, the exact next task, and the recommended model, effort and Ultracode setting. Return the report and stop. [Model handoff protocol](docs/19_AI_DEVELOPMENT_WORKFLOW.md)

Paste this prompt into the first implementation session when ready to start.

> Build this. Start only the first M1 increment for IT WON'T STOP RAINING. Read AGENTS.md, CLAUDE.md, BUILD.md, PROJECT_STATE.md and docs/19_AI_DEVELOPMENT_WORKFLOW.md. Follow the water, architecture, multiplayer and QA specs linked from BUILD.md and open the approved storm and skiff images before visual work. Use the pinned Godot version. Establish the fixed host tick, one deterministic wave parameter and time contract shared by CPU and shader, and a timestamped test hull snapshot that a second process can observe. Verify matching CPU and rendered wave samples per Q02 where applicable, verify host and peer ticks with logs, and inspect the windowed capture. Draw a clear boundary for subsequent buoyancy, deck-relative player movement and synchronization work. Leave the house, bucket and other systems for later increments. Preserve working changes, update PROJECT_STATE.md and relevant decisions with evidence, then reassess the next model and stop with the MODEL HANDOFF READY report.

## History and evidence

- Added the permanent cost-aware handoff and escalation protocol and scoped the first Fable session to the wave and host snapshot architecture. Implementation awaits the owner's “Build this” instruction.
- Inspected all seven approved concepts and linked them from the relevant briefs, art bible and startup instructions. The boat boards guide scale, materials and construction cues across player-designed layouts.
- Phase 0.5 on Windows 11 / Ryzen 7 9700X / RX 9070 XT · Verified official archive hashes, editor build ed1daf0bf, headless import, four 320×180 PNGs, input press/release with runtime property read and Windows x64 EXE/PCK startup. Identical frames passed the comparator. A 50%-changed fixture failed. Verified Blender 5.1.1 background GLB export, local ENet A/B/C and blackout/resume of the UDP relay.
- Three MCP sources reviewed without running them. Preferred licensed candidate jmsansan is pending dependency remediation and live client acceptance. Actual gameplay captures, approved art, Steam partner/ABI validation, a second physical machine and target-floor benchmarks remain outstanding.

- 2026-11-28 · Inspected the empty workspace and prepared the M0 blueprint. Created the public repository for the requested Git workflow. M1 is the first incomplete development gate.
- M0 verification on Windows at `185d4f9` passed from both the workspace and a fresh HTTPS clone made with the Git credential helper disabled. Checked all 24 required files, all 139 relative document links including exact filename case, all 21 equipment IDs, tier multipliers, sample water arithmetic, eight milestones and sixteen QA cards. All 30 external reference URLs returned HTTP 200. The 29 tracked files contain no game implementation.
- GitHub reports public visibility and default branch `main`. The clean clone tracked `origin/main` and passed `git fsck --full`. This verification used two working copies on one Windows machine. Physical second-machine tests are part of M1.
- Future handoffs should append the change, exact tested revision, test commands, machine/peer count, measured result, evidence location and outstanding checks. Keep this page short and put detailed design changes in their owning documents.
