# Audio direction

Start the game with a drip inside the wall. The first bucket has a hollow, domestic pitch the Almighty Bucket will retain after the planet-sized machinery falls silent. Preserve quiet intervals so the sea and Walter's short remarks remain intelligible.

| Sound family | Required recordings/design layers | Drive and spatial behavior |
| --- | --- | --- |
| Hull at sea | Lapping bows, water slap, wood creak, steel resonance, wake hiss | Drive impacts by normal approach speed and wet probes. Use emitter clusters fore/aft. Stop idle loops when beached. |
| Rain and weather | Rain on canvas, timber, metal and water, wind over rails, distant thunder and close lightning | Crossfade cover from roof volumes. Delay thunder by listener distance, schedule critical flash from host tick. Reduced-flash setting retains sound cue. |
| Bucket and tools | Plastic tap, bail squeak, submerged gurgle, slosh, thin trickle and heavy pour, suction motor starve/load/stop | Fill fraction changes resonance. Surface material and flow rate change impact. Let a nearly empty bucket sound different before the HUD changes. |
| Propulsion and machinery | Starter pull, idle/rev/load, motor whine, cranking, turbine spool, pump knocks, pipe rush, valve detent and float switch | Distinguish RPM from thrust. Sidechain the nearest attended machine above distant beds. Map converter tone to real throughput and brownout. |
| People and spaces | Boots on wood/metal, wet sleeve, ladder, breath on surfacing, muffled interiors and underwater wash | Smooth shore/ship and above/below transitions. Keep an accessible clean radio bus. |
| Music and speech | Sparse early notes, pulsed industrial ostinato, sustained impossible harmonics and an unscored final drip | Blend chapter stems with threat and extraction thresholds. Walter delivers lines quietly. Duck beds for dialogue and leave room after the punchline. |

**Implementation plan.** Audio reads speed, submersion, material, weather, cover, machine state and semantic events. Spatialize ordinary effects per listener. Replicate a lightning strike or story line ID once. Use local variation for rain and incidental impacts. Predict the local bucket pickup cue, match it to its confirmed event and avoid doubling it. Limit repeated hits by emitter, group distant pumps into one bed and cap concurrent voices in [performance](18_PERFORMANCE_AND_TECHNICAL_RISKS.md). Interpolate parameters to avoid clicks. Expose the [mix categories](09_UI_UX.md) and add directional captions for important warnings.

**Acquisition.** Start with original bucket/valve field recordings in a controlled space, layered synthesis for motors and commissioned or properly licensed music/voice later. Keep editable source, stems, loop endpoints, sample rate and cue IDs. Aim for 48 kHz masters, mono spatial one-shots and stereo ambience. Record creator, session/asset ID, terms, attribution, source redistribution rights and edits before adding any external file to the public repository. Keep performer consent/releases outside the public tree. Log public-safe provenance in the [manifest](../references/source-manifest.md).

M1 requires hull, rain, footfall, bucket fill/pour and one storm cue audibly tied to action. M3 adds loaded/idle/power-fail loops. M6 uses a storm-to-silence mix ending in one faucet drip. Review under headphones, stereo speakers, muted music and full machinery load. Speech, intake failure and an imminent hazard each need a recognizable cue in a four-player session.
