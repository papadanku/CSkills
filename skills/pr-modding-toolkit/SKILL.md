---
name: pr-modding-toolkit
description: Project Reality BF2 modding toolkit for .con, .tweak, .inc, and .ai scripts, grounded in mods/pr_repo and RealityDocs. Covers ObjectTemplate property lookups, Vars.set variables, AI/ESAI and co-op _bf2 setup, static/destructible/vehicle/weapon/kit/spawner templates, PR Debugger and Python 2.7 log triage, PRBuild repo guardrails, and agent-safe Python 3 audit, trace, scaffold, and conversion scripts. Use when authoring, auditing, converting, tracing, or debugging Project Reality BF2 modding files or working in mods/pr_repo.
---

# Project Reality: BF2 Modding Toolkit (`pr-modding-toolkit`)

Author, edit, audit, convert, trace, and debug Project Reality: BF2 (Refractor 2) `.con`, `.tweak`, `.inc`, and `.ai` scripts using bundled one-level-deep references, templates, and Python 3 automation scripts.

## When to Use

- Looking up PR/BF2 console commands, `ObjectTemplate.*` properties, `Vars.set` variables, `ai*` commands, command-line flags, or polycount/LOD limits.
- Authoring or refactoring `.con`, `.tweak`, `.inc`, or `.ai` files for static buildings, destructibles, terrain/overgrowth, vehicles (`PlayerControlObject`), kits, object spawners, weapons, HUD/menus (`hudBuilder.*`, `swiffHost.*`), or materials.
- Working inside `mods/pr_repo` and checking editable vs generated files (`factions/faction_init.buildtemplate`, `content/` archives, `prbuild_output/` reports, `.svn` metadata, shader parity).
- Tracing `ObjectTemplate` inheritance, `include`/`run` execution chains, or active template context.
- Auditing scripts for multiplayer/co-op parity, engine limits, legacy AI bugs, or broken paths.
- Diagnosing PR:BF2 crashes (CTDs), `RendDX9`/`memory.dll` issues, PR Debugger logs (`mods/pr/logs`, `mods/pr_repo/Logs`, `RealityScript.log`), or Python 2.7 server errors (`settings/python_errors_vRepo.log`).

## Key Gotchas

- **`include` vs `run`**: `include` shares `v_*`/`c_*` variable scope and accepts **no arguments**; `run` isolates scope and passes `v_arg1..N`.
- **`beginRem ... endRem`**: Works inside engine-loaded script files, not in the interactive console.
- **`CRD_EXPONENTIAL/0/180/1`**: Always returns `0` because `Number2` is ignored and `Number1` (mean) is `0`.
- **Generated vs editable files in `pr_repo`**: Edit `factions/faction_init.buildtemplate` (not `faction_init.con`), unpacked source folders (not `content/*.zip`), and `.py` files (not `*.pyc`). Never touch `.svn` metadata (`levels/` has its own nested `.svn`).
- **AI behavior priority**: In `aiSettings.setVehicleBehaviour` and `aiSettings.setBehaviourModifier`, **lower numeric value = higher priority** (examined more frequently).
- **Legacy SAI conditionals**: BF1942 tokens (`AverageStrategicStrength`, `Security`, etc.) and `v_arg3 < 13` fail or always return `0` in BF2 `AIDLL.dll`.
- **Debugger logs**: Errors like collision mesh failures often appear *earlier* in the Debug log, not on the final line. Always scan from the top and ignore benign UV/texcoord warnings unless investigating UV issues.
- **Server Python version**: Game logic in `mods/pr_repo/python/` runs **Python 2.7** (no f-strings or type annotations). Scripts in this skill's `scripts/` folder run **Python 3**.

## Core Workflows

### 1. Tracing and Property Lookup

1. Start from the entry `.con` file and record `GeometryTemplate.create`, `CollisionManager.createTemplate`, and `ObjectTemplate.create`.
2. Run `python3 scripts/trace_templates.py <entry.con> --mod-root <mods/pr_repo> --json` to map templates, components, children, and unresolved `include`/`run` targets.
3. Look up properties, console commands, or tokens with `python3 scripts/lookup_property.py <query> --category <all|ai|objecttemplate|console|vars|tokens>`.

### 2. Authoring and Scaffolding

1. Confirm you are editing source files, not generated outputs (load [the repository layout and build rules](references/repo-layout-and-build-rules.md) when working in `mods/pr_repo`).
2. List templates with `python3 scripts/scaffold_template.py --list`, preview with `--dry-run`, then write into the target folder. Existing files are never overwritten unless `--force` is passed after human confirmation.
3. Preserve original casing, `rem` / `beginRem ... endRem` comments, and `rem ---BeginComp:<Comp> ---` / `rem ---EndComp ---` markers.
4. Put `ObjectTemplate.activeSafe <Class> <Name>` before property edits in `.tweak` files, especially before child sub-templates.
5. Keep multiplayer and co-op parity in sync: `setNetworkableInfo`, `_bf2` one-man co-op vehicle variants, and linked `.ai` files. Do not hand-edit `material/materialmanagerdefine.con` out of sync with PRMaterials.

### 3. Plan-Validate-Execute Conversions (`_nondest` and `_bf2`)

For batch or variant conversions, always preview before writing:

- [ ] Preview output: run `convert_nondest.py <file.con> --dry-run` or `convert_coop_bf2.py <file.con> --dry-run`.
- [ ] Check human review items: for `_bf2` vehicles, inspect printed turret/sub-PCO candidates and confirm driver fire bindings; for `_nondest`, verify lightmap and collision mesh references.
- [ ] Execute write (only pass `--force` if overwriting is approved by the user).
- [ ] Audit generated files: run `python3 scripts/audit_scripts.py <output_dir> --mod-root <mods/pr_repo>`.
- [ ] Re-run `audit_scripts.py` until all errors are resolved.

### 4. Auditing and Pre-Commit Validation

1. Run `python3 scripts/audit_scripts.py <paths...> --mod-root <mods/pr_repo>` (add `--json` for structured agent output or `--fail-on-warning` for strict checks).
2. Fix reported `ERROR` items (syntax blocks, `activeSafe`, `include` with args, `magSize`, `CRD_EXPONENTIAL`, legacy SAI tokens) and review `WARNING` items (generated paths, `setNetworkableInfo`, duplicate properties, unresolved `addTemplate`, unmatched `GuiIndex`).
3. Cross-check [the pre-commit audit checklist](references/guide-pre-commit-audit-checklist.md) and `prbuild_output/FindDuplicateObjects-*.txt` before finalizing.

### 5. Debugging CTDs and Logs

1. Reproduce in windowed mode with the PR Debugger (see [the tools and diagnostics guide](references/tools-and-diagnostics.md)).
2. Run `python3 scripts/parse_pr_log.py <log_file_or_dir> --actionable-only` (supports `mods/pr/logs`, `mods/pr_repo/Logs`, `RealityScript.log`, and `settings/python_errors_vRepo.log`).
3. Cross-reference findings with [the CTD troubleshooting guide](references/guide-ctd-troubleshooting.md).

## Scripts (`scripts/`)

All scripts are Python 3 (PEP 8, 4-space indentation, lean reST docstrings), support `--help`, and use clear exit codes (`0` clean, `1` findings or overwrite refused, `2` bad input/missing files):

- [Script auditor (`--mod-root`, `--fail-on-warning`, `--json`)](scripts/audit_scripts.py): Static linter for `.con`, `.tweak`, `.inc`, and `.ai` files plus `pr_repo` guardrail checks.
- [Template hierarchy tracer (`--mod-root`, `--json`)](scripts/trace_templates.py): Traces `ObjectTemplate` hierarchy, components, and `include`/`run` execution chains.
- [Property and token lookup (`--category`, `--limit`, `--json`)](scripts/lookup_property.py): Searches `references/` (including `object-properties-part-*.md`) for commands, properties, and tokens.
- [Template scaffolder (`--list`, `--dry-run`, `--force`, `--gui-index`, `--ai-name`)](scripts/scaffold_template.py): Scaffolds starter files from `assets/`.
- [Destroyable to `_nondest` converter (`--dry-run`, `--force`)](scripts/convert_nondest.py): Converts destroyable objects into `SimpleObject` variants.
- [Co-op `_bf2` vehicle converter (`--dry-run`, `--force`)](scripts/convert_coop_bf2.py): Generates one-man co-op vehicle variants with turret review notes.
- [Debugger and Python 2.7 log parser (`--actionable-only`, `--include-texcoord`, `--limit`, `--json`)](scripts/parse_pr_log.py): Maps log errors to CTD hints.

## Assets (`assets/`)

Starter templates (all one level deep):

- [Static/destructible `.con` baseline](assets/static-destructible.con.txt)
- [Static/destructible `.tweak` baseline](assets/static-destructible.tweak.txt)
- [Vehicle `PlayerControlObject` `.con` baseline](assets/vehicle-pco.con.txt)
- [Vehicle `PlayerControlObject` `.tweak` baseline](assets/vehicle-pco.tweak.txt)
- [Weapon `.con` baseline](assets/weapon-template.con.txt)
- [Weapon `.tweak` baseline](assets/weapon-template.tweak.txt)
- [Kit `.tweak` baseline (grounded in `pr_repo/objects/kits/`)](assets/kit-template.tweak.txt)
- [Level GPO `ObjectSpawner` `.con` baseline](assets/object-spawner.con.txt)
- [1P animation system `.inc` baseline](assets/animationsystem1p.inc.txt)
- [HUD, `Sound`, and `materialManager.*` `.con` baseline](assets/hud-and-material.con.txt)
- [Weapon and vehicle `.ai` baseline](assets/weapon-and-vehicle.ai.txt)
- [AI behavior modifier weights and bot defaults (grounded in `pr_repo/ai/`)](assets/ai-behaviours-override.ai.txt)

## References (`references/`)

Load only the specific file needed for the current task (all one level deep).

### Repository, Tools, and Guides

- [Repository layout and build rules (`mods/pr_repo`)](references/repo-layout-and-build-rules.md): Editable vs generated files, SVN, shaders, AI/ESAI, and PRBuild.
- [Modding tools, PR Debugger, and diagnostics](references/tools-and-diagnostics.md): RealityDocs tools, debugger setup, log paths, and `RendDX9`/`memory.dll` issues.
- [File roles and lifecycle](references/guide-file-roles-and-lifecycle.md): Execution roles for `.con`, `.tweak`, `.inc`, and `.ai`.
- [Syntax and scoping](references/guide-syntax-and-scoping.md): `include` vs `run` scoping and script syntax details.
- [CRD distributions and template context](references/guide-crd-and-template-context.md): `CRD_*` rules and active template tracking.
- [Archives overview](references/guide-archives-overview.md): Mod archive layout and loading order.
- [Static objects and destructibles](references/guide-static-and-destructibles.md): Static buildings and destructible `Armor` objects.
- [Terrain and level scripts](references/guide-terrain-and-level-scripts.md): Terrain, heightmaps, and level scripts.
- [Vehicles (`PlayerControlObject`)](references/guide-vehicles.md): Vehicle authoring and configuration.
- [Props, deployables, and spawners](references/guide-props-deployables-and-spawners.md): Deployables, props, and spawner templates.
- [Soldiers and kits](references/guide-soldiers-and-kits.md): Soldier and kit configurations.
- [HUD, menus, and materials](references/guide-hud-menus-and-materials.md): `hudBuilder.*`, menus, and material definitions.
- [Weapon and unit AI](references/guide-weapon-and-unit-ai.md): `Weapons.ai` and unit AI templates.
- [Strategic AI and `AIDLL.dll`](references/guide-strategic-ai-and-aidll.md): BF2 `AIDLL.dll` behavior and strategic AI rules.
- [Co-op navmesh and `_bf2` vehicles](references/guide-coop-navmesh-and-vehicles.md): `col3` navmeshing and one-man co-op vehicles.
- [PR Debugger and logs guide](references/guide-pr-debugger-and-logs.md): Reading `mods/pr/logs/` output.
- [CTD troubleshooting guide](references/guide-ctd-troubleshooting.md): Diagnosing crashes to desktop.
- [Pre-commit audit checklist](references/guide-pre-commit-audit-checklist.md): Final checks before committing script edits.
- [Internal and undocumented namespaces](references/guide-namespaces-internal-and-undocumented.md): Undocumented engine namespaces.
- [Object class and enum tokens](references/guide-tokens-objects-and-enums.md): Object classes and enum tokens.
- [AI behavior and type tokens](references/guide-tokens-ai-behaviors-and-types.md): AI behavior and target-type tokens.

### Object Properties (`object-properties-part-*.md`)

- [Object properties part 01 (`3dMapIcon` to `animationSystem1P`)](references/object-properties-part-01.md)
- [Object properties part 02 (`animationSystem3P` to `cockpitSubGeom`)](references/object-properties-part-02.md)
- [Object properties part 03 (`cockpitSubGeom` to `detonation.flashbangAdditiveGlowMaxHoldTime`)](references/object-properties-part-03.md)
- [Object properties part 04 (`detonation.flashbangAdditiveGlowMaxRampTime` to `engineName`)](references/object-properties-part-04.md)
- [Object properties part 05 (`engineType` to `healSpeed`)](references/object-properties-part-05.md)
- [Object properties part 06 (`healStorageSize` to `maxNrOfObjectSpawned`)](references/object-properties-part-06.md)
- [Object properties part 07 (`maxResetSpeed` to `QualityLevel`)](references/object-properties-part-07.md)
- [Object properties part 08 (`radialDirection` to `setSkeletonCollisionBone`)](references/object-properties-part-08.md)
- [Object properties part 09 (`setSoldierExitLocation` to `templateHasBeenUsed`)](references/object-properties-part-09.md)
- [Object properties part 10 (`textureName` to `weaponHud.deviationFactor`)](references/object-properties-part-10.md)
- [Object properties part 11 (`weaponHud.disableOnSprint` to `zRotationSnap`)](references/object-properties-part-11.md)

### Console, AI, Vars, and Asset References

- [AI bots, strategy, and pathfinding](references/ai-bots-strategy-and-pathfinding.md): Bot manager, strategic areas, landing zones, and pathfinding.
- [AI scripts and templates](references/ai-scripts-and-templates.md): AI debug, radio, script hooks, `aitemplate`, and `weaponTemplate` AI properties.
- [AI types and settings](references/ai-types-and-settings.md): AI `IT` target flags, core `ai.*` commands, and `aisettings.*`.
- [Assets polycounts, LOD, and destroyables](references/assets-polycounts-lod-and-destroyables.md): 3D polygon budgets, LOD distances, and destroyable conversion.
- [Command-line options](references/command-line-options.md): Launcher and engine command-line flags.
- [CON script grammar](references/con-script-grammar.md): `.con` and `.tweak` syntax, tokens, variables, and structure rules.
- [Animation system console commands](references/console-animation-system.md): Animation states and blending commands.
- [Audio and sample rates console commands](references/console-audio-and-samplerates.md): Sound playback and sample rate commands.
- [Combat area, spawn, and physics console commands](references/console-gameplay-combatarea-spawn-physics.md): Combat areas, ingame HUD/actions, spawn manager, and physics.
- [Game console commands (`game.*`)](references/console-gameplay-game.md): Match rules, tickets, teams, and gameplay commands.
- [Player, squad, commander, and radio console commands](references/console-gameplay-player-squad-commander.md): Commander assets, player state, squads, and radio commands.
- [Lighting, shadows, and shaders console commands](references/console-graphics-lighting-shadows-shaders.md): Lightmanager, shadowmanager, shadermanager, envmaps, and hemimaps.
- [Meshes, collisions, decals, and textures console commands](references/console-graphics-meshes-collisions-decals.md): Collision meshes, mesh renderer, decals, and texture manager.
- [Renderer console commands (`renderer.*`)](references/console-graphics-renderer.md): Pipeline, post-processing, and draw flags.
- [Sky, weather, particles, and effects console commands](references/console-graphics-sky-weather-effects.md): Skydome, weather, particle systems, and effects.
- [Terrain, heightmap, and vegetation console commands](references/console-graphics-terrain-and-vegetation.md): Terrain rendering, heightmaps, overgrowth, and undergrowth.
- [Matchmaking and scoring console commands](references/console-matchmaking-and-scoring.md): Local server, maplist rotation, profiles, and scoring.
- [HUD builder console commands (`hudBuilder.*`)](references/console-menu-hud-builder.md): Node, bar, button, and minimap commands.
- [Interface and HUD items console commands](references/console-menu-interface-and-hud-items.md): `hudItems.*`, `hudManager.*`, and `menu.*`.
- [Objects and ragdolls console commands](references/console-objects-and-ragdolls.md): `object.*`, `networkableInfo`, and `ragdoll.*`.
- [Geometry and materials console commands](references/console-objects-geometry-and-materials.md): `geometryTemplate.*` and `material.*`.
- [Editor, console, demo, and runtime hosts](references/console-other-editor-and-runtime.md): Editor, console, demo playback, filemanager, swiffhost, pythonhost, and portal.
- [Server commands (`sv.*`)](references/console-other-server-commands.md): Server configuration and administration.
- [Controls, video, general, and manager settings](references/console-settings-controls-video-general.md): Control maps, general settings, settings manager, and video settings.
- [Haptic settings part 1 (`addWeaponClassMap` to `setPhysicsSEASmoothTimeZHigh`)](references/console-settings-haptic-part-1.md)
- [Haptic settings part 2 (`setPhysicsSEASmoothTimeZLow` to `setTurnSensitivitySOLDIER`)](references/console-settings-haptic-part-2.md)
- [Vars.set reference part 01 (`Vars.set` to `demo-fspeed`)](references/console-vars-part-01.md)
- [Vars.set reference part 02 (`demo-slomo-cam` to `phy-fri-wheel2`)](references/console-vars-part-02.md)
- [Vars.set reference part 03 (`phy-gas` to `ragdoll_legForwardAngle`)](references/console-vars-part-03.md)
- [Vars.set reference part 04 (`ragdoll_legForwardFactor` to `zipline-soldier-height`)](references/console-vars-part-04.md)
