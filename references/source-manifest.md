# Reference and rights manifest

Reviewed 2026-11-28. Owner-approved concept illustrations are cataloged below alongside linked research. “Candidate” means further license and build review is required before shipping.

## Owner-approved visual references

The owner supplied these PNGs and authorized their publication in this public repository as project art direction. They are concept illustrations for reference review. Actual game captures provide QA evidence. Creator or generation details, source inputs and terms for reuse beyond this repository are unrecorded. Record those details before using the PNGs in game exports or other distributed media. See the [concept index](concepts/README.md) for the pre-implementation review and the [asset manifest](asset-candidates.md) for production candidates.

| Image | Approved reference use |
| --- | --- |
| [Bucket Against the Endless Storm](concepts/ocean-weather/Bucket%20Against%20the%20Endless%20Storm.png) | Storm, wave form, wet materials, first-person bucket grip and warm light against the ocean. |
| [Storm-Flooded Neighborhood at Midnight](concepts/flooded-environments/Storm-Flooded%20Neighborhood%20at%20Midnight.png) | Neighborhood massing, warm windows and porch lighting, debris and storm reflections. |
| [Weathered Starter Skiff](concepts/boat-stages/Weathered%20Starter%20Skiff%20Concept%20Board.png) | Skiff proportions, plank construction, wear and practical gear grouping. |
| [Tier 3 Midgame Boat](concepts/boat-stages/Tier%203%20Midgame%20Boat%20Concept%20Board.png) | Modular growth, visible circulation, warm interiors and early industrial assemblies. |
| [The Godkiller](concepts/boat-stages/The%20Godkiller_%20Endgame%20Extraction%20Vessel.png) | Endgame scale, crane and plant silhouettes, modular bays and inhabited work spaces. |
| [Walter Puddles](concepts/walter/Walter%20Puddles%20Character%20Concept%20Sheet.png) | Stylized rainwear, expressions, poses, material cues and tool handling. |
| [God of Rain](concepts/god-of-rain/God%20of%20Rain_%20Final%20Boss%20Concept%20Board.png) | Storm-body scale, silhouette, cascading water and light hierarchy. |

## Linked research

| Source and material reviewed | Rights / production status | Intended use |
| --- | --- | --- |
| Unruled Games' [No Asteroids description](https://store.steampowered.com/app/5527800/No_Asteroids/) | Developer product material. Link only. | Translate quantifiable objective, physical work and concurrent automation into an original loop. |
| Rare's [SIGGRAPH paper](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf) and [GDC art direction talk](https://www.gdcvault.com/play/1025015/Visual-Adventures-on-Sea-of) | Presentation/stills for research. No production media clearance established. | Cloud silhouette, ocean contact and horizon readability. |
| Mark Finch's [water chapter](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) and [hull section paper](https://www.jstage.jst.go.jp/article/kansaiks/226/0/226_85/_article/-char/en) | Publications linked for concepts. No sample code or figures imported. | Independent wave sampler and authored hull generator. |
| homkathon [style collection](https://github.com/homkathon/awesome-opus-game-art-styles/tree/e9e92c3018f5276741d80d6058decb15ab05cbc4) and [LICENSE](https://github.com/homkathon/awesome-opus-game-art-styles/blob/e9e92c3018f5276741d80d6058decb15ab05cbc4/LICENSE) | Contributor work dedicated under CC0 1.0. Third-party creator videos in x-posts/media and original creator cover frames/images in x-posts/previews are explicitly excluded. Linked packs, game screenshots and third-party works require their own rights check. | Read-only style index and demo references. No skill installation. |
| BinarySpecter's [AI pirate ship](https://github.com/BinarySpecter/glm-5.3-pirate-ship) | No repository license identified in the inspected GitHub metadata. Reference only. | Procedural mast, deck and hull silhouette test. |
| Author's [Windward demo](https://github.com/sbobyn/avbd-ship-demo) | Project reports MIT code, separate asset credits and notices. Project reports a CC0 ship asset. Use links only here. | Compare foam at hull contact and how sky reflection degrades at lower settings. |
| Artificial Analysis [AA-3D](https://artificialanalysis.ai/evaluations/aa-3d) | Published methodology and examples, no production content. | Blind visual review technique. |
| [Godot engine license](https://godotengine.org/license/), [engine docs](https://docs.godotengine.org/en/stable/) | MIT engine, preserve notices and review bundled third-party components in the pinned export. Documentation has its own terms. | Candidate editor, runtime and native export. |
| [Steam peer source](https://github.com/expressobits/steam-multiplayer-peer), [Valve networking](https://partner.steamgames.com/doc/features/multiplayer/networking), [Valve release process](https://partner.steamgames.com/doc/store/releasing) | Candidate peer code has MIT license. Steamworks SDK, redistributables and partner access are governed separately by Valve terms. Keep partner material out of the public tree. | Validate lobby/transport boundary and release checklist. |
| [Unity Personal](https://unity.com/products/unity-personal), [HDRP water](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.1/manual/water-capabilities-of-the-water-system.html) | Proprietary engine and plan terms. Verify eligibility at adoption and release. | Fallback engine research. |
| [Three.js license](https://github.com/mrdoob/three.js/blob/dev/LICENSE), [Electron license](https://github.com/electron/electron/blob/main/LICENSE) | MIT project licenses. Bundled Chromium and third-party components require their own notices. | WebGPU desktop comparison, no dependency selected. |

## Adding an asset later

Phase 0.5 records commercial asset candidates and raw-source terms in the [asset manifest](asset-candidates.md). [Godot examples](godot-implementation-notes.md) and [MCP sources](godot-mcp-review.md) are linked for study. The official editor and templates are installed per user outside the repository.

Record its creator, original URL or original recording session, acquisition date, revision/hash, license evidence, permitted commercial derivatives and **public source redistribution**, attribution, edits, repository path or authorized retrieval procedure, and reviewer. A purchasable asset with binary-game distribution terms can still require private source storage. Give authorized collaborators a documented way to acquire it and record the expected hash. If it is essential to opening the project on another machine, prefer an independently authored, publicly shareable source. Apply the same rule to fonts, sounds and generated art with external inputs. Record credits alongside the artifact when anything enters production.
