# Decision log

**Confirmed charter, 2026-11-28.** Preparation only for this delivery. Steam PC, first-person 5–8 hour target, single persistent boat, 1–4 unrestricted survivors, cinematic stylized mid-poly, water/sailing first, 90-day fiction, three progression resources and the original bucket finale. The owner requested a public repository under Slahie with portable pull/push access. A future explicit “Build this” starts the first incomplete milestone.

## Working decisions

| Date / ID | Status | Choice and reason | Revisit trigger |
| --- | --- | --- | --- |
| 2026-11-28 · D01 | Proposed | Try Godot 4 Forward+, Jolt, typed GDScript, native shaders and Windows x64 exports. One toolchain covers scene editing and multiplayer tests. Unity is the comparison if the engine fails the same fixtures. | M1 exported frame, deck or transport gates fail after focused fixes. |
| 2026-11-28 · D02 | Proposed | Single listen-host simulation and save. Solo uses the same command path. Deck-local movement and a common tick address the highest-risk interaction. | Measured corrections exceed Q05 or frame transitions fail Q04. |
| 2026-11-28 · D03 | Proposed | Shared geometric wave bands, local rendering detail, finite room volumes, staged regional flood levels. This gives a visible scoop and a coherent ocean at different scales. | Q02 parity or Q06 conservation fails. |
| 2026-11-28 · D04 | Proposed | One keel with socket modules and aggregate hull mass. Five ship silhouettes and six equipment tiers progress independently. | Loaded ship stability or access fails during refit review. |
| 2026-11-28 · D05 | Proposed | Gross extraction, processed receipts and irreversible elimination are distinct. Band-preserving lots prevent mixing water to inflate value. | Ledger tests fail or players cannot describe which action changes the flood. |
| 2026-11-28 · D06 | Proposed | One active region, independent explorers, readiness for route/day transitions, playable emergency continuity after day zero. | Solo pace or separated co-op playtests show material dead time. |
| 2026-11-28 · D07 | Provisional balance | Use [equipment data](../planning/equipment.csv), chapter gates, a 60 Hz host and the [hardware envelope](18_PERFORMANCE_AND_TECHNICAL_RISKS.md) as starting values. | Replace with measured values and retain the fixture and build revision. |
| 2026-11-28 · D08 | Confirmed publication, proposed workflow | Public Git repository, main as the shared integration branch, optional topic branches for concurrent sessions. Project-specific public license has not been selected. | Owner chooses project license or collaboration policy. |

## Open questions and closure evidence

Phase 0.5 resolves the editor/template pin from D01/D07. Godot 4.7.2 standard produced a hardware-rendered Windows export and local four-process ENet exchange. The [setup record](20_DEVELOPMENT_SETUP.md) gives the exact revision. Game-scale engine suitability and the Steam choice remain open.

| Question | Gate / owner | What settles it |
| --- | --- | --- |
| Which tuned physics settings and Steam peer binary work with the pinned engine? | M1 architecture, M7 release | Test the game host/client on two machines. Verify peer ABI, account path and notices. |
| How much horizontal wave displacement survives near-boat parity and floor GPU budget? | M1 water | Record Q01/Q02 and GPU traces for matched Gerstner and simplified variants. |
| Are copied deck collisions necessary for predicted players? | M1 movement | Compare surface seams, turn/reboard traces and drift in profiles B/C. |
| Which hardware floor and late hull limits are supportable? | M3/M5 performance, M7 final | Run four distant players and full machine fixture on physical candidates. |
| Can first-time solo crews reach each tier using guaranteed contracts within 5–8 hours? | M2/M4/M6 design | Measure trip time, purchase delays and boss clear for solo and four. |
| Which final sounds, music and voices can ship and be shared? | M4 audio, M7 release | Approved provenance, rights and credits for each production asset. |

Append a dated row or superseding decision with scope, alternatives, rationale and test evidence. Link the owning spec and update [project state](../PROJECT_STATE.md) so a fresh agent sees the current choice.
