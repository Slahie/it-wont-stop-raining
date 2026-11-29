# IT WON'T STOP RAINING

*One man. One bucket. Eight billion people counting on him.*

A first-person incremental action simulator for Steam PC. Walter Puddles tries to save his house with a plastic bucket. Five to eight hours later, that same bucket is aboard a flying drainage plant, and Walter has a service call at the source of the rain. Play alone or with up to three other survivors. Everyone can steer, build, explore and operate every tool.

This repository contains the development blueprint. Start with [current project state](PROJECT_STATE.md) and [build order](BUILD.md). A future instruction to **Build this** starts the first incomplete milestone.

For Claude Code, open the clone and use [CLAUDE.md](CLAUDE.md). Other coding agents start with [AGENTS.md](AGENTS.md).

For a new Windows workstation, follow the [verified Godot setup](docs/20_DEVELOPMENT_SETUP.md). The [visual and multiplayer QA runbook](docs/21_VISUAL_TESTING.md) includes checks that work before the game exists.

## Find a specification

| Question | Authoritative documents |
| --- | --- |
| What experience are we making? | [Design pillars](docs/01_GAME_DESIGN.md) · [Story and regions](docs/02_STORY_AND_WORLD.md) · [Player loops](docs/03_GAMEPLAY_LOOP.md) |
| What changes as the player gets stronger? | [Economy](docs/04_PROGRESSION_AND_ECONOMY.md) · [Boat](docs/05_BOAT_CONSTRUCTION.md) · [Content inventory](docs/11_CONTENT_CATALOG.md) · [Finale](docs/12_FINAL_BOSS.md) |
| How should the world look, sound and handle? | [Water and sailing](docs/06_WATER_AND_SAILING.md) · [Art bible](docs/07_ART_DIRECTION.md) · [UI and accessibility](docs/09_UI_UX.md) · [Audio](docs/10_AUDIO_DESIGN.md) |
| Who owns state and how do we prove it works? | [Architecture and saves](docs/08_TECHNICAL_ARCHITECTURE.md) · [Networking](docs/17_MULTIPLAYER.md) · [QA](docs/14_QUALITY_ASSURANCE.md) · [Performance and risks](docs/18_PERFORMANCE_AND_TECHNICAL_RISKS.md) |
| What comes next and why? | [Roadmap](docs/13_DEVELOPMENT_ROADMAP.md) · [Decision log](docs/16_DESIGN_DECISIONS.md) · [AI handoff](docs/19_AI_DEVELOPMENT_WORKFLOW.md) · [Research](docs/15_REFERENCE_RESEARCH.md) |

## Work from another machine

Clone once using Git. Public reads work without signing in.

```sh
git clone https://github.com/Slahie/it-wont-stop-raining.git
cd it-wont-stop-raining
git status -sb
```

For sequential work on the shared `main` branch, commit or stash local changes before switching machines. Start and finish sessions with the following commands. Stage the paths you actually changed.

```sh
git switch main
git pull --ff-only origin main
# Work and update PROJECT_STATE.md
git add -- path/to/changed-file
git commit -m "Describe the completed change"
git pull --rebase origin main
git push origin main
```

Replace the example path and commit message. A push publishes committed files. On the next machine, pull before opening the project. Each machine needs its own GitHub sign-in as Slahie or a collaborator with write access to push. Keep credentials in the local credential manager.

For overlapping sessions, branch from updated main with `git switch -c feature/short-name`, then `git push -u origin HEAD`. On another clone run `git fetch origin` and `git switch --track origin/feature/short-name` the first time. Open a pull request into main when ready. If a push is rejected, fetch and reconcile the incoming changes, rerun the affected checks, then push normally. Preserve other contributors' commits. Engine versions, source assets cleared for this public repository, and import settings must travel with future commits. Build caches, personal settings and credentials stay local.
