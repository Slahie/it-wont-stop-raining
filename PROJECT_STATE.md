# Project state

Updated 2026-11-28. **Phase 0.5 · Development readiness complete.** The first implementation milestone is **M1 · Ocean, sailing and multiplayer technical foundation**. Fable begins gameplay implementation on the owner's next “Build this” instruction. Start with [BUILD.md](BUILD.md).

| Area | Last known state |
| --- | --- |
| Workspace | Design blueprint, two readiness guides, QA tools, licensing research and original concept briefs. There is no game project in the workspace. |
| Gameplay implementation | Not started. No playable feature, executable, engine installation or runtime dependencies were produced during M0. |
| Completed planning | Design and story, six regional identities, six tool tiers, five boat refits, water ledger, wave model, authority model, save recovery, campaign finale, milestone gates and QA procedures. |
| Architecture | Godot 4.7.2 standard and Windows templates pinned. Forward+/Vulkan export tested with Jolt selected. Listen-host gameplay, deck frames and hybrid water still need M1 evidence. [Architecture](docs/08_TECHNICAL_ARCHITECTURE.md) · [network contract](docs/17_MULTIPLAYER.md) |
| Last verified game build / tests | None. Gameplay, rendering, save migration and campaign tests await implementation. |
| Multiplayer and performance | One Godot ENet host and three client processes exchanged reliable markers directly and through B/C relays on one PC. Calibration export ran on RX 9070 XT. Deck drift, wave parity, game performance and Steam remain open. [Risk register](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md) |
| Bugs / placeholders | No game build to triage. Prepared art briefs await approved original images. Numerical tables and hardware targets remain provisional. |
| Repository | Public GitHub origin under Slahie, integration branch main. See [multi-machine instructions](README.md). History and exact commits are available through Git. |

## Resume at the helm

1. Read [agent instructions](AGENTS.md), [roadmap](docs/13_DEVELOPMENT_ROADMAP.md) and [decision log](docs/16_DESIGN_DECISIONS.md). Preserve the M1 scope.
2. Reuse the [pinned editor and templates](docs/20_DEVELOPMENT_SETUP.md). Follow the [M1 QA runbook](docs/21_VISUAL_TESTING.md), [source notes](references/godot-implementation-notes.md) and [concept queue](references/concepts/README.md). No MCP activation is required.
3. Establish the tick, shared wave query and hull snapshot. Make a second process see a stationary player remain on a marked deck point while the boat turns. Then add the house, storm and bucket.
4. Use [QA cards Q01–Q07](docs/14_QUALITY_ASSURANCE.md), the [capture board](references/visual-board.md) and [hardware budgets](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md). Keep early failures reproducible.

## History and evidence

- Phase 0.5 on Windows 11 / Ryzen 7 9700X / RX 9070 XT · Verified official archive hashes, editor build ed1daf0bf, headless import, four 320×180 PNGs, input press/release with runtime property read and Windows x64 EXE/PCK startup. Identical frames passed the comparator. A 50%-changed fixture failed. Verified Blender 5.1.1 background GLB export, local ENet A/B/C and blackout/resume of the UDP relay.
- Three MCP sources reviewed without running them. Preferred licensed candidate jmsansan is pending dependency remediation and live client acceptance. Actual gameplay captures, approved art, Steam partner/ABI validation, a second physical machine and target-floor benchmarks remain outstanding.

- 2026-11-28 · Inspected the empty workspace and prepared the M0 blueprint. Created the public repository for the requested Git workflow. M1 is the first incomplete development gate.
- M0 verification on Windows at `185d4f9` passed from both the workspace and a fresh HTTPS clone made with the Git credential helper disabled. Checked all 24 required files, all 139 relative document links including exact filename case, all 21 equipment IDs, tier multipliers, sample water arithmetic, eight milestones and sixteen QA cards. All 30 external reference URLs returned HTTP 200. The 29 tracked files contain no game implementation.
- GitHub reports public visibility and default branch `main`. The clean clone tracked `origin/main` and passed `git fsck --full`. This verification used two working copies on one Windows machine. Physical second-machine tests are part of M1.
- Future handoffs should append the change, exact tested revision, test commands, machine/peer count, measured result, evidence location and outstanding checks. Keep this page short and put detailed design changes in their owning documents.
