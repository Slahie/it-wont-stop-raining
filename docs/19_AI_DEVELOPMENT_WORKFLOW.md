# Model-independent development workflow

A fresh clone carries the source of truth. Start with [agent instructions](../AGENTS.md), [build order](../BUILD.md), [handoff state](../PROJECT_STATE.md) and the first open [roadmap gate](13_DEVELOPMENT_ROADMAP.md). A user saying “Build this” authorizes the next implementation increment. Inspect the repository before proposing a framework or claiming a test result.

## Choose work that ends in observable play

For M1 a good first increment is “the second client sees the skiff turn at the same timestamp and a stationary deck mark stays under their feet.” Define the preconditions, fixed seed, acceptance threshold, touched interfaces and captured evidence first. Build a thin path through actual input, authoritative simulation and presentation, then test host and peer separately. A pretty one-camera ocean cannot close the moving-deck gate.

Fable is a suggested collaborator for ocean rendering, buoyancy, procedural art, synchronization and visual refinement. Opus is a suggested collaborator for construction, progression, substantial gameplay systems and refactors. Codex can own implementation, supporting systems, documentation, debugging, tests or review. Any capable agent can own any lane. Where supported and authorized, reserve higher reasoning effort or multi-agent workflows such as Ultracode-style sessions for initial architecture, rendering design, reference frames, difficult desyncs or major audits. A single agent can follow every step.

## Parallel work and handoff

- One integrator owns the tick contract, definitions, save schema, scene composition and decision log for a given increment. Agree on field names, units, coordinate frames, revision numbers and fixtures before splitting work.
- After contract approval, the ocean owner can edit wave field/material and parity fixture. Movement owner edits deck controller and transition tests against a fixed hull trace. Art owner edits house kit/materials. Integrator alone edits the shared test scene and merges the results. Give each task a topic branch or worktree and explicit file boundaries.
- If two designs conflict, record alternatives and compare against the same saved fixture. Reconcile on one contract before merging callers. Preserve existing working features, data and compatibility. Keep expensive structural rewrites tied to a measured failure.
- Sync and publish using the [Git workflow](../README.md). A push requires appropriate user authorization. Keep source assets and their metadata portable. Exported binaries, stores, secrets, private SDKs and local captures need separate approved destinations.
- Before ending a session run the gate tests, inspect the game in motion, fix regressions, and record branch/revision, platform, commands, result, evidence location, remaining gaps and next action in project state. Update the relevant spec and [decision log](16_DESIGN_DECISIONS.md) when a contract changes. If a render or multiplayer test is unavailable, record the exact limitation and the first runnable check for the next machine.
