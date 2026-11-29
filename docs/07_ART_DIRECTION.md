# Art bible

**Cinematic stylized mid-poly 3D is the confirmed visual target.** From the helm, the player should recognize a crane by its hooked elbow, see rain washing over painted steel and read a rooftop's silhouette through three bands of mist. Compose the view around an action, such as the warm window that marks the nearest safe landing.

## Regional color script

| Region | Shadow / body / accent swatches (sRGB) | Light, distance and landmark |
| --- | --- | --- |
| Neighborhood | #364858 / #687466 / #D3AE55 | Slate sky, wet timber, warm interiors. A yellow bucket sits against a dark sill. Roof ridges step into blue-gray haze. |
| Drowned City | #30495B / #697C83 / #CB713C | Steel and dirty brick. A sodium-lit crane marks the intake. Let windows group into bands. |
| Open Ocean | #18384C / #287080 / #E7AB62 | Long blue swells against warm rust. Separate a leaning freighter from cloud banks with a narrow rim of light. |
| Dead Zone | #292D46 / #51616D / #B5DDE1 | Curtains of rain, dull steel, one pale lightning path. Keep the next buoy legible from the previous one. |
| The Eye | #392D55 / #6B72A6 / #D8B66D | Violet shadow, blue water, gold glint at the inverted falls. Floating forms cast coherent shadows. |
| The Heavens | #302D52 / #536BAD / #F4DFA1 | Dark torso against supernatural white cloud, gold source ring. Reserve brightest white for the final droplet. |

## Form, materials and scale

Work in meters. Build around a 1.75 m player, a 0.9 m rail and broad gloved grips 3–5 cm thick. Use a large primary form, a secondary functional form and a small number of close-up details. Round silhouettes and bevel exposed rims until they catch light at first-person distance. Use tapered uprights, uneven plank ends and layered fenders to distinguish the skiff from a box. Put dents where a tool would strike. Bake fine detail into normals. Keep collision simpler than the visual mesh.

Create a shared library for weathered wood, chipped paint over steel, rubber hose, translucent reinforced plastic, canvas and wet glass. Bare steel is metallic. Painted steel reads through edge chips. Start roughness near 0.65 on dry paint and 0.25 in wet patches. Break reflections along gravity-driven runoff and frequently handled edges. Author restrained painterly gradients locked to material and light direction. Aim for one shared trim sheet per industrial kit with consistent texel scale (start around 256 px/m on scenery, double for hand tools). Size by visible use and profile. Repeated props receive palette/roughness variants from approved swatches.

Characters have readable coats, boots and gloves, a relaxed center of gravity and rain-heavy hems. Give Walter recognizable workwear, creased sleeves and a faded forklift patch. Survivor customization changes silhouette details and colors without indicating abilities. Machines need an identifiable intake, force-producing component, discharge and operator station. Animate the full load change as a pump winds up, its hose firms, tank level rises, then the relief flap settles. Keep hand contacts aligned through camera FOV changes.

## Repeatable production pipeline

1. Choose a reference question and three views from the [shot board](../references/visual-board.md). Block silhouettes against the region's darkest and brightest backgrounds.
2. Produce parametric hulls from mirrored station curves and a continuous sheer line. Generate deck planks within that outline, paired ribs, trim caps and fenders. Expose length, beam, flare and weathering seed. Bake meshes, normals, simple collision and LODs when stable. For houses, assemble a small bay kit of sill, frame, wall, stair, roof and interior water boundary.
3. Apply shared materials, then add functional attachments, asymmetric wear, masked wetness and one moving detail. Author beams, cutouts and bevels explicitly. A primitive blockout stays labeled in state until replaced.
4. Compose sky, one directional key and a limited number of local practical lights. Use height fog to separate near, middle and far silhouettes. Lightning briefly lights clouds, sea and wet decks together. Supply reduced-flash and low-cost variants. Reserve bloom for intense local sources.
5. Review a turntable or in-engine walkaround, then the actual player's views in rain, backlight and motion. Save matched captures, compare the low preset and revise the asset if a tester cannot locate the interaction. Review rig motion, contact shadows, UV seams and LOD pops during a pan. Use conventional chart paper, stenciled labels and instrument faces for UI.

Art review rejects a final asset whose only distinguishing feature is its color, repeated raw primitives, noisy high-frequency foam, mismatched photo assets or machine motion unrelated to throughput. Inspect the bucket at arm's length and the Godkiller at horizon distance. External assets need provenance, source-redistribution rights, palette fit and the same render review. See [source manifest](../references/source-manifest.md), [water rendering](06_WATER_AND_SAILING.md), [UI](09_UI_UX.md) and [QA](14_QUALITY_ASSURANCE.md).
