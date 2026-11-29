# Water accounting and provisional balance

Credits purchase tools, salvaged materials become ship components, and Nimbus Matter funds research. Power in kW is an operating limit. Water in liters is cargo and an objective. The host tracks integer milliliters, integer currency and fixed-point conversion remainders in 64-bit-safe ranges. Use decimal strings for large integers in JSON or tooling that cannot round-trip them exactly.

## Follow one liter

1. **Extracted** is a gross flow measurement. Transfer at most the source's available volume, the tool's rate times elapsed time and remaining receiver capacity. Debit and credit in one transaction. Returning the bucket to the same room restores its waterline and earns nothing.
2. **Processed** records raw water consumed by a receipt. Plain early water goes to a one-way relief delivery. Later a converter destroys the Nimbus structure in tagged storm water. Preserve the source band through storage, mixing, splits and retries. Track lots or integer sub-balances per band.
3. **Permanently eliminated** is the supernatural subset actually destroyed. It increments the global campaign total once. Gross extraction never decrements global flood load. Relief deliveries, spills and purified ordinary water give zero permanent credit. An integrated late machine has separate intake and conversion stages in the same transaction. Display the last drop as a story flag plus its measured volume.

For a finite room in a closed test, initial water plus authored inflow equals remaining world water, held raw water, recorded discharge/spill, relief deliveries and permanently eliminated water combined. Processed and gross extracted counters are observations across those transfers and stay outside that sum. Do not count a spill into a simulated room both as discharge and as remaining water. The offshore source is a separately metered inlet. Track its admitted water, then apply the same equation. Daily rain and regional flood stages are explicit inputs. Never lower an entire ocean mesh by one bucket.

**Campaign display.** Once Vale identifies Nimbus, the radio tracks a provisional 750,000,000 L of supernatural feedwater to eliminate across the monitored supply network. Report cumulative elimination and current L/s side by side. This is the source feeding the flood through supernatural multiplication. Display local water removed separately on the room gauge. At 1%, 10% and 50%, mark one authored downstream gauge, exposed platform or break in the cloud shelf on the chart. Crossing a threshold posts one persistent event, even if a large batch crosses all three. Release the stage change when the affected area is safe to stream. Completing the volume target and isolating the source are both required for the last drop. Preserve pre-finale elimination and let the mantle feed any remainder during the encounter. At the divine extractor's rated flow the entire target takes about 12 active minutes, providing a solo ceiling for the final extraction workload before movement and interruptions.

## Balance workbook

[Equipment CSV](../planning/equipment.csv) is authoritative for proposed prices, research cost in Nimbus, capacities, net electrical draw or supply, and rated throughput. A rate applies during active use. A bucket's value averages a complete practiced dip/pour cycle. Collector buffers describe carried or intake capacity. Processors list feed capacity and conversion rate. Integrated units list both stages' common maximum sustained rate. The finisher operates on an event. Generators list supply, and storage has no intake motor. An improved insert and the final retrofit keep the original bucket identity.

| Tier and gate | Signature L/s · multiplier over previous signature | New verb / bottleneck relieved | Typical campaign elapsed on entry |
| --- | --- | --- | --- |
| 1 · house/relief dock | 2 · baseline | Scoop, pour, hand-prime inaccessible corners | 0 min |
| 2 · city winding recovered | 16 · 8× | Vacuum while wading, aim around a sill, carry a portable battery | 25–45 min |
| 3 · survey core raised | 128 · 8× | Lay a hose over the rail and crane larger salvage | 70–110 min |
| 4 · relay ring energized | 1,024 · 8× | Latch a pump, assign a drone socket and explore while it runs | 125–195 min |
| 5 · Eye vanes aligned | 32,768 · 32× | Harvest atmosphere and clear a navigable channel through a weather front | 200–295 min |
| 6 · ascent chart decoded | 1,048,576 · 32× | Hold a divine body segment in the intake, then isolate its source | 265–400 min |

Each signature needs a different presentation. At T1 hear the bucket bail hit its rim. T2 adds a motor pitch and a translucent barrel. At T3 a ribbed hose straightens under load and sends a sheet down the gunwale. At T4 the pump flywheel and drone lamps keep time even when Walter steps away. At T5 a folding induction ring draws a visible corridor through rain. At T6 a distant cloud arm folds into a pressure bell while the deck falls silent around the original bucket.

| Source band / route | Processing terms per completed batch | First guaranteed opportunity |
| --- | --- | --- |
| Municipal / relief | 16 L pays 8 credits. No Nimbus. | Starter drum and dock service are free. A 48 L drum pays 24 credits. |
| City anomaly / lab | 64 L pays 16 credits. Analysis consumes the sample for research, yields 1 Nimbus, zero permanent credit. | Lab accepts a sealed sample before a converter exists. |
| Open Ocean / field converter | 512 L pays 48 credits and 1 Nimbus. Eliminate all 512 L. | Survey core awards a hand-fed converter fixture rated 256 L/s and a 12 kW generator. |
| Dead Zone / converter | 4,096 L pays 96 credits and 2 Nimbus. Eliminate the batch volume. | Relay berth provides a second generator bus rated 32 kW. |
| Eye / integrated or converter | 131,072 L pays 192 credits and 4 Nimbus. | Eye berth supplies 64 kW continuous. Storm harvest adds a temporary buffer. |
| Heavens / integrated | 4,194,304 L pays 384 credits and 8 Nimbus. | Ascent alternator provides 128 kW continuous. |

Incomplete processed batches pay proportionally by accumulating integer payout remainders per band, persisted once per campaign. Elimination tracks the actual converted volume immediately. Process city lab samples as recorded one-way deliveries. Generation and battery discharge are power sources, with surplus charging finite kWh packs. At 1 kW a 0.1 kWh pack runs the vacuum six minutes. Berth recharge is free. Supply values are shared capacities, so players can prioritize intake, propulsion or shielding from the panel.

**Pacing checks.** Sixteen starter scoops yield 128 L and 64 credits, enough for the insert after eight scoops. The first city winding contract grants 160 credits, 4 materials and the portable pack. Later story contracts guarantee the cost and substrate for the next essential capability or a loaner install at the berth. Supply quest parts through fixed pickups, including the first research sample. Optional orders buy wider layouts and convenience. At 1,024 L/s an isolated 8,192 L hold empties in 8 active seconds compared with 68 minutes at 2 L/s before walking time. Use larger sites and new actions as rates climb. Industrial tanks store effective source-liters in compressed Nimbus cells after T4. Their physical mass curves and shell limits are defined in [construction](05_BOAT_CONSTRUCTION.md).

Track minutes to first purchase, first automatic extraction and completion per crew size. Vary optional salvage and number of simultaneous targets. Hold shared prices, unlocks and objective totals fixed across crew sizes. Tune travel and guaranteed contracts first if a solo player must repeat an unchanged task three times. [Transaction integrity](17_MULTIPLAYER.md) · [balance tests](14_QUALITY_ASSURANCE.md).

**Unlock keys used by the worksheet.** `house` starts at wake-up. `relief_dock` follows the first delivery. `city_winding` follows recovery of the motor winding. `survey_core` follows the winch recovery and field converter commissioning. `relay_ring` follows the stored-discharge listening test. `eye_vanes` follows alignment at the suspended station. `source_chart` follows fitting the atmospheric retrofit and decoding the ascent route. `source_isolated` follows shutdown of the supply and attainment of the shared elimination target. Story commissioning fixtures provide sufficient power and intake to earn their own unlocks, including a single-use buoy capacitor for the relay test before the crew can build a lightning mast.
