# One boat, five refits

The original keel carries a persistent boat ID, patched transom and yellow bucket hook. Hull sections grow around it. Decks, machines and player attachment anchors refer to this boat throughout ascent. Equipment has six tech tiers while the ship has five physical milestones.

| Refit | Recognizable shape | Essential space and new capability |
| --- | --- | --- |
| Rowboat | Working fishing skiff, low stern, patched plank and rubber fenders | Oar, emergency radio, crate, bucket hook. Fit the first outboard at the relief dock. |
| Floating Workshop | Wide timber side platform and warm canvas roof | Bench, bed, battery, barrel, compact electric pump and motor. Give the operator a clear sightline past the roof. |
| Salvage Vessel | Reinforced steel waist and a crane boom higher than the wheelhouse | Generator room, dive ladder, tool rack, crane, intake and tank bank. Heavy loads can be stowed low. |
| Ocean Drainer | Multiple decks around a visible central pipe run | Drone bay, industrial converters, weather radar, lightning mast, large engines and a walkable maintenance lane. |
| Godkiller | The original bow visible beneath plated bulwarks and enormous induction rings | Storm shield, atmospheric thrusters, divine extractor and containment. Walk from the bucket hook to the cloud intake. |

## Placement and structural edits

Proposed 2 m foundation grid in boat space, quarter-turn rotations, half-cell mounts for wall fixtures. Each definition declares footprint, orientation, height, supported sockets, mass and power ports. Hulls expose edge sockets, decks require connected foundations or supports, stairs reserve both landings and headroom. Place walls, railings, furnishings, propulsion and functional modules via the same validation path. Central power/water buses auto-connect compatible modules on linked platforms. Use a single visible header pipe per bay. The panel shows routing and priority without individual wiring.

Preview local geometry, cost, displacement, clearance, access and post-edit handling. At commit the host validates occupied cells, prerequisite research, affordability, support to keel, critical access to helm/ladder, player sweeps and machine input/output clearance. Reserve, spend, place and revise the collision graph as one edit. Distinct cells can both succeed. Overlapping attempts consume resources once. Keep useable old collisions until replacements are ready at a tick boundary. Reject removal under a standing player. A loaded tank must transfer its contents or offer an explicit spill preview. Relocating a machine retains its instance ID, contents and settings. Dismantling previews refund and displaced attachments. Protect the last viable helm, access route and original bucket hook.

## Loads, stability and forgiveness

Combine dry module masses and tank contents about the keel to estimate center of mass and rotational inertia. Ordinary water adds approximately 1 kg/L. Rate-limited ballast assists lateral trim. A T4+ compressed reservoir specifies maximum contained effective liters and maximum loaded mass on its module card, e.g. 16,384 L maps linearly to 500 kg cargo at full load. Overfilled inputs stop. Apply mass changes over a short transition while conserving ledger quantity. Hull additions extend the probe footprint and displacement budget. Higher loads reduce freeboard, acceleration and turn response. Engines increase available thrust. Tall cranes affect roll. Preview predicted draft and stability as “comfortable,” “low freeboard” or “add flotation.” Disallow a refit that would make a safe berth departure impossible.

Proposed initial tolerances are a 0.9 m clear passage, step-free helm access on the starting deck and 2 m headroom at stairs. Keep a recovery ladder usable on each exterior deck plan. Built-in damping rights an abandoned hull and a tow returns it to berth with cargo intact. At extreme designs prefer advertised cell, deck and machine limits over simulating a separate rigid body per plank. Reference limits and stress fixtures in [performance](18_PERFORMANCE_AND_TECHNICAL_RISKS.md).

## Machine readout

Every active module shows inlet, action and outlet. Idle pumps settle. Working pumps vibrate and send bubbles along a header. Full tanks trip a float. Unpowered machines coast down and show a mechanical flag. Define machine updates in [architecture](08_TECHNICAL_ARCHITECTURE.md), control contention in [networking](17_MULTIPLAYER.md) and the rendered silhouette review in [art direction](07_ART_DIRECTION.md).
