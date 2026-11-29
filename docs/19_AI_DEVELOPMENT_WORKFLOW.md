# Model-independent development workflow

A fresh clone carries the source of truth. Start with [agent instructions](../AGENTS.md), [build order](../BUILD.md), [handoff state](../PROJECT_STATE.md) and the first open [roadmap gate](13_DEVELOPMENT_ROADMAP.md). A user saying “Build this” authorizes the next implementation increment. Inspect the repository before proposing a framework or claiming a test result.

## Choose work that ends in observable play

For M1 a good first increment is “the second client sees the skiff turn at the same timestamp and a stationary deck mark stays under their feet.” Define the preconditions, fixed seed, acceptance threshold, touched interfaces and captured evidence first. Build a thin path through actual input, authoritative simulation and presentation, then test host and peer separately. A pretty one-camera ocean cannot close the moving-deck gate.

## Choose the model for the next task

Choose the least expensive model and reasoning mode that can meet the task's quality bar. The assignments are recommendations. Actual complexity, evidence and acceptance criteria govern the choice.

| Model or mode | Suitable work |
| --- | --- |
| Fable with Ultracode | Initial technical architecture, ocean rendering architecture, advanced water shaders, boat buoyancy and sailing physics, multiplayer moving-platform architecture, difficult synchronization, complex integration and major architectural reviews. Reserve this mode for an exceptionally complex problem with a bounded outcome. |
| Fable without Ultracode | Advanced graphics and visual refinement, procedural 3D assets, atmospheric rendering, animation quality, complex mechanics, major gameplay improvements, difficult bugs and final boss systems. |
| Opus | Implementation against established architecture, boat construction, equipment and machinery, progression and economy, automation, inventory, narrative, content production, gameplay refinement and moderate technical problems. |
| Codex | Clearly specified or routine features, supporting systems, UI, content definitions and data entry, routine bug fixes, testing and regressions, documentation, build tooling and cleanup. |

## Stop at a stable boundary

Before starting another substantial task, ask **“Does the next task actually require my current model and reasoning mode?”** Stop and hand off once the assigned complex unit is implemented, tested and documented and its architecture is clear enough for another agent to continue. Reassess as soon as Ultracode is no longer justified or a lower-cost model can deliver the next task at the required quality. A milestone can span several sessions. Finish and verify the current coherent unit before switching. If an escalation is necessary mid-unit, preserve a recoverable baseline, isolate or clearly identify unfinished changes and document the failing checks. Keep an unstable system out of the working baseline.

## First Fable session

On the owner's first **“Build this”**, start M1 with a scoped Fable and Ultracode session where that mode is available and authorized. Prioritize the rendering architecture, shared CPU/GPU wave calculations, ocean shader, buoyancy and steering, deck-relative player motion and host synchronization. Use the build order and the first pending task in the project state. Prove each contract in an independently testable increment. Reassess after every increment and hand off routine work as soon as the relevant interfaces and fixtures are stable. [Build sequence](../BUILD.md) · [Project state and first-session prompt](../PROJECT_STATE.md)

## Escalate based on evidence

Escalate when repeated, distinct debugging attempts fail to explain the root cause, when evidence points to a major architecture change, when graphics or physics problems remain unresolved, or when multiplayer sync becomes unstable. Escalate when the current approach jeopardizes performance or maintainability or repeatedly misses visual acceptance criteria. Record relevant files, exact reproduction steps, commands and observations, attempted fixes and what each ruled out. Recommend a higher-capability model and the reasoning mode needed to investigate the specific issue. Use the same handoff report. Stop after preserving a recoverable state.

## Prepare and deliver the handoff

1. Complete the logical unit, preserve working changes and run the relevant tests. Inspect rendered gameplay when applicable. Report actual outcomes and identify any check that could not run.
2. Update [PROJECT_STATE.md](../PROJECT_STATE.md) with the current milestone, completed work, outstanding issues, branch or revision, relevant paths, decisions, commands, evidence and the exact next task. Update the owning specification or [decision log](16_DESIGN_DECISIONS.md) when a contract changes.
3. Fill out the report below. Record the current model and reasoning mode from the session when known. Mark unavailable information as unknown. Recommend a specific next model and effort and give an explicit YES or NO for Ultracode. Supply a paste-ready prompt with the objective, starting files, scope boundary, verification and expected exit condition.
4. Return the report to the user and stop execution. The user chooses when to start the next session. A recommendation does not change the active model or mode. Report a switch only after an authorized, supported switch actually occurred.

```text
MODEL HANDOFF READY

Current model:
Current reasoning mode:
Completed work:
Verified test results:
Outstanding issues:
Current milestone:
Next task:
Recommended next model:
Recommended reasoning effort:
Ultracode required: YES/NO
Reason for switching:
Exact next prompt:
```

## Parallel work and repositories

- One integrator owns the tick contract, definitions, save schema, scene composition and decision log for a given increment. Agree on field names, units, coordinate frames, revision numbers and fixtures before splitting work.
- After contract approval, the ocean owner can edit wave field/material and parity fixture. Movement owner edits deck controller and transition tests against a fixed hull trace. Art owner edits house kit/materials. Integrator alone edits the shared test scene and merges the results. Give each task a topic branch or worktree and explicit file boundaries.
- If two designs conflict, record alternatives and compare against the same saved fixture. Reconcile on one contract before merging callers. Preserve existing working features, data and compatibility. Keep expensive structural rewrites tied to a measured failure.
- Sync and publish using the [Git workflow](../README.md). A push requires appropriate user authorization. Keep source assets and their metadata portable. Exported binaries, stores, secrets, private SDKs and local captures need separate approved destinations.
- Before ending a session run the gate tests, inspect the game in motion, fix regressions, and record branch/revision, platform, commands, result, evidence location, remaining gaps and next action in project state. Update the relevant spec and [decision log](16_DESIGN_DECISIONS.md) when a contract changes. If a render or multiplayer test is unavailable, record the exact limitation and the first runnable check for the next machine.
