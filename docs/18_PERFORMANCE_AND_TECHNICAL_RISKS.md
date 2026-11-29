# Performance targets and technical risks

All figures below are provisional engineering targets. Hardware requirements for the Steam page require measured exports. Measure the host as a player with three connected clients.

| Benchmark profile | Initial machine and export | Acceptance after shader warm-up |
| --- | --- | --- |
| Reference | Windows 11 x64, Ryzen 5 3600 or Core i5-10400, GTX 1660 Super 6 GB or similar, 16 GB RAM, SSD, 1080p medium | 60 fps target, p95 frame ≤16.7 ms, p99 ≤25 ms. Host fixed step p95 ≤8 ms. |
| Floor candidate | Windows 11 x64, 4-core/8-thread CPU, GTX 1050 Ti 4 GB or equivalent supported GPU, 8 GB RAM, SSD, 720p low | 30 fps target, p95 frame ≤33.3 ms, p99 ≤50 ms. Same 60 Hz authoritative simulation and water model. |
| Network | Listen host + 3 clients, regional impairment matrix in [QA](14_QUALITY_ASSURANCE.md) | Steady outbound ≤96 KiB/s per remote client, ≤288 KiB/s host total excluding explicitly measured join bursts. |

Log CPU model, GPU/driver, RAM, OS, renderer, exact export revision, resolution, preset, weather seed, peers, tick rate and capture duration. Record CPU main/physics, GPU, VRAM, working set, draw calls, awake bodies, network bytes, stale snapshots and max corrections. Measure three 120 s passes after 30 s warm-up. Keep cold-load hitch data separately. Run a ten-minute soak with repeated joins and a route transition. Check memory after the second cycle stabilizes. Provisional goals are ≤3 GB VRAM at floor and ≤4 GB game working set there.

## Scene budgets and degradation order

- M1 exercise one house, four players, full rain and docking. M3 add a 64-cell two-deck boat, 16 powered modules and 24 awake props. M5/M7 stress a 256-cell, three-deck boat, 64 working machines and 48 nearby awake props, with four players exploring separate interest cells. Include an asymmetrical load, distant site, particles and lightning in the same run.
- Batch repeated hull sections by material and spatial chunk. Merge collision within a deck bay. Rebuild edited bays at tick boundaries and sleep stowed cargo. Use simplified hull/house LODs provisionally at 25/70/160 m, fogged impostors beyond. Hysteresis prevents flicker. Keep navigation landmarks visible as silhouettes past detail range. Load adjacent cells ahead of the boat and unload only when no player or critical tracked action needs them.
- Start with ≤120k near-water triangles on medium, ≤50k on low. Stitch rings and use distance-filtered normals. Prefer probes/sky and quarter- or half-resolution reflections before increasing grid density. Cut optional screen-space detail, cloud samples, spray and shadow distance first. Retain gameplay wave bands, hazard telegraphs and deck collision on all presets.
- Start at one shadowed sun, at most two nearby shadowed practicals, 8k active cosmetic particles on medium/2k low and 32 nearby audio voices. Pool rain, spray and recurring sound emitters. Simplify distant factories to one audio bed and a few animated instances, while the bounded ledger scheduler tracks all active machinery.
- Profile the hull alone, then add players, mist, running machines and a client joining during streaming in turn. If an effect misses budget, capture frame timings and compare a matched screenshot before accepting or cutting it. Measure content limits on floor hardware before making them purchase restrictions.

## Risk register

| Priority / gate | Failure signal | Experiment and fallback | Owner |
| --- | --- | --- | --- |
| P0 · M1 deck reference frames | Stationary player drifts, clips, inherits velocity twice or snaps on a turn | Repeat turn/jump at 120 ms RTT. Overlay hull and foot at the same tick. Fix epoch/pose ordering. Try a deck-local collision proxy if dynamic contacts remain unstable. | Movement + networking |
| P0 · M1 ocean parity and render cost | Hull floats above crest or ocean exceeds floor budget | Sample CPU and displaced mesh at common time across ring seams. Reduce horizontal displacement or wave count consistently. Keep cosmetic normals. | Ocean + rendering |
| P0 · M2/M3 save/ledger integrity | Lost or doubled purchase, divergent tank, invalid latest save | Interrupt at each journal/checkpoint boundary and reconnect. Use sequential durable checkpoints for scarce actions if journal recovery proves unreliable. | Persistence + economy |
| P1 · M1/M3 shared physics | Props launch hull, oscillate in grip, duplicate on drop | Soak two grabbers and a rotating hull. Use host leases, limited impulses and local attached cargo at rest. | Physics |
| P1 · M3 modular boat | Editing under load stalls host, breaks navigation or changes trim catastrophically | Race edits on adjacent cells, measure rebuild and re-run dock drill with loaded tanks. Merge per bay, cap validated dimensions, redistribute flotation. | Construction |
| P1 · M2/M5 extraction scale | Negative room volume, overflow, frames stall as rates climb | Sweep empty/full transitions and maximum campaign values. Use integer remainders, O(active intakes) transfers and authored flood stages. | Economy + world |
| P1 · M5 industry and streaming | Four separated players and 64 machines bust tick or GPU budget | Profile union of interest cells, batch flow, sleep props, stage cell loads and trim optional VFX. | Performance |
| P1 · M1/M7 Steam transport | Peer extension ABI mismatch, join works only in editor or offline play breaks | Test two signed-in accounts on clean exports, cold invite and relay availability. Isolate transport behind adapter. Assess alternative peer implementation on same protocol. | Networking + release |
| P2 · M4/M6 reachability and pace | Solo stuck at a shared switch, forced grinding or custom hull blocked from the finale | Run minimum-loadout campaign, loaner check and every boss checkpoint. Widen lane, add latched action, adjust contract grant. | Design + QA |

Record test evidence and residual risk in [project state](../PROJECT_STATE.md). Escalate an essential pillar at risk through the [decision log](16_DESIGN_DECISIONS.md).
