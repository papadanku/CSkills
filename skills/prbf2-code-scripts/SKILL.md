---
name: prbf2-code-scripts
description: Comprehensive Project Reality (BF2) modding reference and script engineering suite. Combines the full RealityDocs reference catalog (AI code, CON script grammar, command-line options, console commands, ObjectTemplate properties, Vars.set variables, and asset guidelines) with workflows and tools for authoring, editing, auditing, converting, and debugging .con, .tweak, .inc, and .ai scripts. Use whenever working with BF2 or PR ObjectTemplate configs, static buildings, destructibles, terrain, vehicles, command posts, deployables, soldiers, kits, weapons, HUD/menus, materials, console commands, or AI/co-op bots.
---

# prbf2-code-scripts

Author, edit, audit, convert, and debug Project Reality (Refractor 2 / BF2 engine) `.con`, `.tweak`, `.inc`, and `.ai` scripts using the bundled references, domain guides, templates, and Python utilities.

## When to Use

- Looking up PR/BF2 console commands, `ObjectTemplate.*` properties, `Vars.set` variables, `ai*` commands, command-line flags, or polycount/LOD guidelines.
- Creating, editing, or refactoring `.con`, `.tweak`, `.inc`, or `.ai` files for static buildings, destructibles, terrain/overgrowth, vehicles (`PlayerControlObject`), deployables, soldiers/kits, weapons, HUD/menus (`hudBuilder.*`, `swiffHost.*`), or materials.
- Tracing `ObjectTemplate` inheritance, `include`/`run` execution chains, or active template context.
- Auditing scripts for multiplayer/co-op parity, LOD/lightmap/collision issues, dead code, or broken paths.
- Debugging PR:BF2 crashes (CTDs), broken objects/vehicles/HUDs, or bot/co-op AI behavior.

## Directory

Load only the specific file needed for the current task.

### References (`references/`)

- [The AI bots, strategy, and pathfinding reference](references/ai-bots-strategy-and-pathfinding.md): Load for bot manager, strategic areas, landing zones, and pathfinding commands.
- [The AI scripts, debug, and templates reference](references/ai-scripts-and-templates.md): Load for AI debug, radio, script hooks, `aitemplate`, `aitemplateplugin`, and `weaponTemplate` AI properties.
- [The AI types, flags, and settings reference](references/ai-types-and-settings.md): Load for AI `IT` target flags, core `ai.*` commands, and `aisettings.*` configuration.
- [The assets polycounts, LOD, and destroyables reference](references/assets-polycounts-lod-and-destroyables.md): Load for 3D polygon budgets, LOD distances, and converting destroyable objects.
- [The command-line options reference](references/command-line-options.md): Load for launcher and engine command-line flags.
- [The CON script grammar reference](references/con-script-grammar.md): Load for `.con` and `.tweak` syntax, tokens, variables, and structure rules.
- [The animation system console reference](references/console-animation-system.md): Load for animation states and blending commands.
- [The audio and sample rates console reference](references/console-audio-and-samplerates.md): Load for sound playback and sample rate commands.
- [The combat area, spawn, and physics console reference](references/console-gameplay-combatarea-spawn-physics.md): Load for combat areas, ingame HUD/actions, spawn manager, and physics commands.
- [The game console commands reference](references/console-gameplay-game.md): Load for `game.*` match rules, tickets, teams, and gameplay commands.
- [The player, squad, commander, and radio console reference](references/console-gameplay-player-squad-commander.md): Load for commander assets, player state, squads, and radio commands.
- [The lighting, shadows, and shaders console reference](references/console-graphics-lighting-shadows-shaders.md): Load for lightmanager, shadowmanager, shadermanager, envmaps, and hemimaps.
- [The meshes, collisions, decals, and textures console reference](references/console-graphics-meshes-collisions-decals.md): Load for collision meshes, mesh renderer, decals, and texture manager commands.
- [The renderer console reference](references/console-graphics-renderer.md): Load for `renderer.*` pipeline, post-processing, and draw flags.
- [The sky, weather, particles, and effects console reference](references/console-graphics-sky-weather-effects.md): Load for skydome, weather, particle systems, and effects commands.
- [The terrain, heightmap, and vegetation console reference](references/console-graphics-terrain-and-vegetation.md): Load for terrain rendering, heightmaps, overgrowth, and undergrowth commands.
- [The matchmaking and scoring console reference](references/console-matchmaking-and-scoring.md): Load for local server, maplist rotation, profiles, and scoring commands.
- [The HUD builder console reference](references/console-menu-hud-builder.md): Load for `hudBuilder.*` node, bar, button, and minimap commands.
- [The interface and HUD items console reference](references/console-menu-interface-and-hud-items.md): Load for `hudItems.*`, `hudManager.*`, and `menu.*` commands.
- [The objects and ragdolls console reference](references/console-objects-and-ragdolls.md): Load for `object.*`, `networkableInfo`, and `ragdoll.*` commands.
- [The geometry and materials console reference](references/console-objects-geometry-and-materials.md): Load for `geometryTemplate.*` and `material.*` commands.
- [The ObjectTemplate reference part 01](references/console-objecttemplate-part-01.md): Load for `objectTemplate.*` (`3dMapIcon` to `animationSystem1P`).
- [The ObjectTemplate reference part 02](references/console-objecttemplate-part-02.md): Load for `objectTemplate.*` (`animationSystem3P` to `cockpitSubGeom`).
- [The ObjectTemplate reference part 03](references/console-objecttemplate-part-03.md): Load for `objectTemplate.*` (`cockpitSubGeom` to `detonation.flashbangAdditiveGlowMaxHoldTime`).
- [The ObjectTemplate reference part 04](references/console-objecttemplate-part-04.md): Load for `objectTemplate.*` (`detonation.flashbangAdditiveGlowMaxRampTime` to `engineName`).
- [The ObjectTemplate reference part 05](references/console-objecttemplate-part-05.md): Load for `objectTemplate.*` (`engineType` to `healSpeed`).
- [The ObjectTemplate reference part 06](references/console-objecttemplate-part-06.md): Load for `objectTemplate.*` (`healStorageSize` to `maxNrOfObjectSpawned`).
- [The ObjectTemplate reference part 07](references/console-objecttemplate-part-07.md): Load for `objectTemplate.*` (`maxResetSpeed` to `QualityLevel`).
- [The ObjectTemplate reference part 08](references/console-objecttemplate-part-08.md): Load for `objectTemplate.*` (`radialDirection` to `setSkeletonCollisionBone`).
- [The ObjectTemplate reference part 09](references/console-objecttemplate-part-09.md): Load for `objectTemplate.*` (`setSoldierExitLocation` to `templateHasBeenUsed`).
- [The ObjectTemplate reference part 10](references/console-objecttemplate-part-10.md): Load for `objectTemplate.*` (`textureName` to `weaponHud.deviationFactor`).
- [The ObjectTemplate reference part 11](references/console-objecttemplate-part-11.md): Load for `objectTemplate.*` (`weaponHud.disableOnSprint` to `zRotationSnap`).
- [The editor, console, demo, and runtime hosts reference](references/console-other-editor-and-runtime.md): Load for editor, console, demo playback, filemanager, swiffhost, pythonhost, and portal commands.
- [The server commands reference](references/console-other-server-commands.md): Load for `sv.*` server configuration and administration commands.
- [The controls, video, general, and manager settings reference](references/console-settings-controls-video-general.md): Load for control maps, general settings, settings manager, and video settings.
- [The haptic settings reference part 1](references/console-settings-haptic-part-1.md): Load for `hapticSettings.addWeaponClassMap` to `hapticSettings.setPhysicsSEASmoothTimeZHigh`.
- [The haptic settings reference part 2](references/console-settings-haptic-part-2.md): Load for `hapticSettings.setPhysicsSEASmoothTimeZLow` to `hapticSettings.setTurnSensitivitySOLDIER`.
- [The Vars.set reference part 01](references/console-vars-part-01.md): Load for `Vars.set` to `demo-fspeed`.
- [The Vars.set reference part 02](references/console-vars-part-02.md): Load for `demo-slomo-cam` to `phy-fri-wheel2`.
- [The Vars.set reference part 03](references/console-vars-part-03.md): Load for `phy-gas` to `ragdoll_legForwardAngle`.
- [The Vars.set reference part 04](references/console-vars-part-04.md): Load for `ragdoll_legForwardFactor` to `zipline-soldier-height`.

### Guides (`guides/`)

- Grammar:
    - [The file roles and lifecycle guide](guides/grammar/file-roles-and-lifecycle.md): Load to understand `.con`, `.tweak`, `.inc`, and `.ai` execution roles.
    - [The syntax and scoping guide](guides/grammar/syntax-and-scoping.md): Load for `include` vs `run` scoping and script syntax details.
    - [The CRD and template context guide](guides/grammar/crd-and-template-context.md): Load for `CRD_*` distributions and active template tracking.
- Objects:
    - [The archives overview guide](guides/objects/archives-overview.md): Load for mod archive layout and loading order.
    - [The static and destructibles guide](guides/objects/static-and-destructibles.md): Load when authoring static buildings or destructible `Armor` objects.
    - [The terrain and level scripts guide](guides/objects/terrain-and-level-scripts.md): Load when editing terrain, heightmap, or level scripts.
    - [The vehicles guide](guides/objects/vehicles.md): Load when editing `PlayerControlObject` vehicles.
    - [The props, deployables, and spawners guide](guides/objects/props-deployables-and-spawners.md): Load for deployables, props, and spawner templates.
    - [The soldiers and kits guide](guides/objects/soldiers-and-kits.md): Load for soldier and kit configurations.
    - [The HUD, menus, and materials guide](guides/objects/hud-menus-and-materials.md): Load for `hudBuilder.*`, menus, and material definitions.
- AI and co-op:
    - [The weapon and unit AI guide](guides/ai-and-coop/weapon-and-unit-ai.md): Load when editing `Weapons.ai` or unit AI templates.
    - [The strategic AI and AIDLL guide](guides/ai-and-coop/strategic-ai-and-aidll.md): Load for BF2 `AIDLL.dll` behavior and strategic AI rules.
    - [The co-op navmesh and vehicles guide](guides/ai-and-coop/coop-navmesh-and-vehicles.md): Load for `col3` navmeshing and `_bf2` co-op vehicles.
- Debugging and auditing:
    - [The PR debugger and logs guide](guides/debugging-and-auditing/pr-debugger-and-logs.md): Load when reading `mods/pr/logs/` output.
    - [The CTD troubleshooting guide](guides/debugging-and-auditing/ctd-troubleshooting.md): Load when diagnosing crashes to desktop.
    - [The pre-commit audit checklist](guides/debugging-and-auditing/pre-commit-audit-checklist.md): Load before finalizing script edits.
- Properties:
    - [The internal and undocumented namespaces guide](guides/properties/namespaces-internal-and-undocumented.md): Load for undocumented engine namespaces.
    - [The object and enum tokens guide](guides/properties/tokens-objects-and-enums.md): Load for object class and enum tokens.
    - [The AI behavior and type tokens guide](guides/properties/tokens-ai-behaviors-and-types.md): Load for AI behavior and type tokens.

### Assets (`assets/`)

- [The static and destructible .con template](assets/static-destructible.con.txt): Structural baseline for static/destructible `.con` files.
- [The static and destructible .tweak template](assets/static-destructible.tweak.txt): Structural baseline for static/destructible `.tweak` files.
- [The vehicle PCO .con template](assets/vehicle-pco.con.txt): Structural baseline for vehicle `PlayerControlObject` `.con` files.
- [The vehicle PCO .tweak template](assets/vehicle-pco.tweak.txt): Structural baseline for vehicle `PlayerControlObject` `.tweak` files.
- [The HUD and material .con template](assets/hud-and-material.con.txt): Structural baseline for `hudBuilder.*`, `Sound`, and `materialManager.*` files.
- [The weapon .con template](assets/weapon-template.con.txt): Structural baseline for weapon `.con` files.
- [The weapon .tweak template](assets/weapon-template.tweak.txt): Structural baseline for weapon `.tweak` files.
- [The 1P animation system .inc template](assets/animationsystem1p.inc.txt): Structural baseline for 1P animation `.inc` files.
- [The weapon and vehicle .ai template](assets/weapon-and-vehicle.ai.txt): Structural baseline for `.ai` files.

### Scripts (`scripts/`)

All scripts support `--help` and `--json` where applicable:

- [audit_scripts.py](scripts/audit_scripts.py): Pre-commit linter and static auditor for `.con`, `.tweak`, `.inc`, and `.ai` files.
- [Trace_templates.py](scripts/trace_templates.py): Traces `ObjectTemplate` hierarchy, components, and `include`/`run` execution chains.
- [convert_nondest.py](scripts/convert_nondest.py): Converts destroyable `.con`/`.tweak` objects into `_nondest` `SimpleObject` variants.
- [convert_coop_bf2.py](scripts/convert_coop_bf2.py): Generates `_bf2` one-man co-op vehicle `.con`/`.tweak` variants.
- [scaffold_template.py](scripts/scaffold_template.py): Scaffolds new `.con`, `.tweak`, `.inc`, or `.ai` files from `assets/`.
- [parse_pr_log.py](scripts/parse_pr_log.py): Parses `mods/pr/logs/` and maps errors to CTD hints.
- [lookup_property.py](scripts/lookup_property.py): Searches `references/` and `guides/properties/` for command signatures and notes.

## Core Workflows

### 1. Tracing and Parsing

1. Start from the entry `.con` file and record every `GeometryTemplate.create`, `CollisionManager.createTemplate`, and `ObjectTemplate.create`.
2. Follow `include` (shared `v_*`/`c_*` scope, no args) and `run` (isolated scope, `v_arg1..N`) in execution order.
3. Track the active `ObjectTemplate` cursor across every `create`, `activeSafe`, `active`, and `addTemplate` call so each property maps to the right parent or child sub-template.
4. Run [trace_templates.py](scripts/trace_templates.py) for complex hierarchies or look up commands with [lookup_property.py](scripts/lookup_property.py).

### 2. Editing

1. Preserve original casing, `rem` / `beginRem ... endRem` comments, and `rem ---BeginComp:<Comp> ---` / `rem ---EndComp ---` markers.
2. Ensure `ObjectTemplate.activeSafe <Class> <Name>` precedes property edits in `.tweak` files, especially before child sub-templates.
3. Keep multiplayer and co-op parity in sync: verify `setNetworkableInfo`, `_bf2` one-man co-op vehicle variants, and linked `.ai` (`Weapons.ai` / `Objects.ai`) files.
4. Do not hand-edit `material/materialmanagerdefine.con` out of sync with PRMaterials.
5. Start new files from `assets/` templates or run [scaffold_template.py](scripts/scaffold_template.py).

### 3. Auditing and Validation

1. Run [audit_scripts.py](scripts/audit_scripts.py) on modified files and fix any reported issues before proceeding.
2. Check active template context, `addTemplate` targets, asset paths (meshes, `.collisionmesh`, `.ssc`/`.ogg`, `.ske`/`.baf`, `.tga`/`.dds`), `col3` presence, `NetworkableInfo`, and HUD `GuiIndex` links.
3. Re-run [audit_scripts.py](scripts/audit_scripts.py) until clean.

### 4. Debugging CTDs

1. Reproduce with the PR Debugger in windowed mode and inspect `mods/pr/logs/`, scanning earlier `Error`/`Assert` lines rather than only the last line.
2. Run [parse_pr_log.py](scripts/parse_pr_log.py) and walk through [the CTD troubleshooting guide](guides/debugging-and-auditing/ctd-troubleshooting.md).

## Gotchas

- `beginRem ... endRem` works in files loaded by the engine, not in the interactive console.
- `CRD_EXPONENTIAL/0/180/1` always returns `0` because `Number2` is ignored and `Number1` (mean) is `0`.
- `include` shares `v_*` variables and accepts no arguments; `run` isolates scope and passes `v_arg1..N`.
- Legacy BF1942 SAI conditionals (`AverageStrategicStrength`, `Security`, etc.) and `v_arg3 < 13` fail or return `0` in BF2 `AIDLL.dll`.
