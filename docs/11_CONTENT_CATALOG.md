# Production content inventory

This is the proposed first production set. Story ownership is in [chapters](02_STORY_AND_WORLD.md), rates and prices in the [equipment worksheet](../planning/equipment.csv). Author once, vary function and silhouette by region. Each site must give a player a new action, shortcut, meaningful salvage choice or discovery.

| Region kit | Hero site and reuse | Common salvage / guaranteed unique | Hazard / authored change |
| --- | --- | --- | --- |
| Neighborhood | Walter's house, window/porch/sill kit reused at a relief store | Hinges, plastic crates / original bucket and valve key | Indoor inflow, floating chairs / recess drain exposes hatch |
| Drowned City | Lift pit in a flooded factory, rooftop shop and loading bay from one steel-bay kit | Pipe and plate / city motor winding | Current between towers / old landing steps resurface |
| Open Ocean | Survey wreck and half-submerged container ship built from cargo-bay kit | Cable, bearings / converter core | Cross-swell and loose containers / recovery buoy relights |
| Dead Zone | Listening ring, three beacon mounts and ruined pump arches | Conductor scrap / relay ring calibration | Repeating lightning, opposing currents / safe lane appears |
| The Eye | Suspended station, vane gallery and inverted-fall approach | Shield foil / pressure-vane record | Updrafts and reversed flow / ascent corridor opens |
| The Heavens | Cloud shelf, divine intake and storm-body segments built from storm/cloud kit | Optional relic plate / source seal and final drop | Moving storm wall / sunlight over a clear route home |

## Boat kit and machine definitions

| Module family | Player-facing states | Inputs → result, including failure |
| --- | --- | --- |
| Original keel, side float, foundation, wall, floor, stair, ladder, rail, bunk, decoration | Preview, placed, reserved, removed | Socket and material → reachable deck space, displacement or shelter. Occupied cell or obstructed ladder rejects. |
| Oar, outboard, engine, helm, thruster and shield | Idle, commanded, loaded, cooling | Throttle/power → thrust or shield interval. Stalled engine idles safely. Helm lease releases on departure. |
| Bench, catalog terminal, radio, chart and radar | Available, in use, objective ready | Player command → one shared purchase/research/story flag or personal view. Busy state is brief and visible. |
| Generator, portable pack, storm mast, battery bus | Charging, supplying, saturated | Capacity in kW and energy in kWh → allocation to priority loads. Curtail supply cleanly at capacity. |
| Drum, tank and compressed cell | Empty, receiving, full, dispensing | Tagged water lots → finite storage. Keep overflow at source or explicitly spill with accounting. |
| Pump, suction cannon and drone | Priming, running, starved, obstructed, full | Approved source socket + power → timed raw transfer. A drone returns to dock if the route or target is lost. |
| Field converter, automated plant and divine extractor | Spool, convert, coast, power loss | Tagged raw volume + power → one processing receipt and eligible elimination/rewards. Resume with saved fractional state. |
| Crane and salvage rack | Swing, grip, lift, stow | Valid lifting point → one leased prop or one claimed salvage item. Disconnect lowers held cargo safely. |

**Minimum content path.** M1 uses one house, one skiff with a clear walkway for four, one original bucket design with ordinary copies for other players, one water recess, one berth and one storm. M2 introduces the relief dock and first purchases. M3 needs two compatible hull extensions, an upper deck and powered pump/converter pair for construction testing. Use test fixtures for later tech until M4 supplies campaign rewards. M4 opens playable routes, reusing the six kit designs while deferring construction of the Heavens encounter to M6. M5 builds industrial and ascent variants. M6 adds the celestial source and kitchen epilogue.

Socket placement stores a stable ID, allowed props, depth, exclusion radius and safe approach. Generate common salvage from region, day and site seed. Cap large loose items by physics budget. A fixed part always has a known recovery location after disconnect or obstruction. Test two seeds for safe ladders, clearance on the shipping lane and an attainable mandatory pickup. Exceptional salvage can decorate the boat or shorten construction time. [Construction](05_BOAT_CONSTRUCTION.md) · [scope budgets](18_PERFORMANCE_AND_TECHNICAL_RISKS.md).
