# Project state

Updated 2026-11-28. **Current milestone 0 · Project preparation complete.** The first implementation milestone is **M1 · Ocean, sailing and multiplayer technical foundation**. A future “Build this” starts with [BUILD.md](BUILD.md).

| Area | Last known state |
| --- | --- |
| Workspace | Started empty, with no engine project or earlier game files. The repository now contains agent entry points, nineteen numbered system documents, a planning worksheet, an original shot board and a reference/rights manifest. |
| Gameplay implementation | Not started. No playable feature, executable, engine installation or runtime dependencies were produced during M0. |
| Completed planning | Design and story, six regional identities, six tool tiers, five boat refits, water ledger, wave model, authority model, save recovery, campaign finale, milestone gates and QA procedures. |
| Architecture | Proposed Godot 4 Forward+, Jolt and typed GDScript, listen host, relative deck coordinates, hybrid water and versioned host saves. Read [architecture](docs/08_TECHNICAL_ARCHITECTURE.md) and [network contract](docs/17_MULTIPLAYER.md). |
| Last verified game build / tests | None. Gameplay, rendering, save migration and campaign tests await implementation. |
| Multiplayer and performance | No peers or benchmark exports run. Deck drift, wave parity, transport and largest boat load are open. See [risk register](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md). |
| Bugs / placeholders | No runtime available for defect triage. No placeholder game assets. Numerical tables, hardware profiles and timing windows are provisional design data. |
| Repository | Public GitHub origin under Slahie, integration branch main. See [multi-machine instructions](README.md). History and exact commits are available through Git. |

## Resume at the helm

1. Read [agent instructions](AGENTS.md), [roadmap](docs/13_DEVELOPMENT_ROADMAP.md) and [decision log](docs/16_DESIGN_DECISIONS.md). Preserve the M1 scope.
2. Pin a stable engine patch and matching export templates. Exercise a windowed export and headless peer. Record versions and reproducible commands in BUILD.md.
3. Establish the tick, shared wave query and hull snapshot. Make a second process see a stationary player remain on a marked deck point while the boat turns. Then add the house, storm and bucket.
4. Use [QA cards Q01–Q07](docs/14_QUALITY_ASSURANCE.md), the [capture board](references/visual-board.md) and [hardware budgets](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md). Keep early failures reproducible.

## History and evidence

- 2026-11-28 · Inspected the empty workspace and prepared the M0 blueprint. Created the public repository for the requested Git workflow. M1 is the first incomplete development gate.
- M0 verification on Windows at `185d4f9` passed from both the workspace and a fresh HTTPS clone made with the Git credential helper disabled. Checked all 24 required files, all 139 relative document links including exact filename case, all 21 equipment IDs, tier multipliers, sample water arithmetic, eight milestones and sixteen QA cards. All 30 external reference URLs returned HTTP 200. The 29 tracked files contain no game implementation.
- GitHub reports public visibility and default branch `main`. The clean clone tracked `origin/main` and passed `git fsck --full`. This verification used two working copies on one Windows machine. Physical second-machine tests are part of M1.
- Future handoffs should append the change, exact tested revision, test commands, machine/peer count, measured result, evidence location and outstanding checks. Keep this page short and put detailed design changes in their owning documents.
