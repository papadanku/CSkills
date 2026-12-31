# Repository Layout and Build Rules (`pr_repo`)

This reference documents the structure and editing guardrails of the Project Reality: BF2 development repository (`mods/pr_repo`), version-controlled with Subversion (`.svn` in both root and `levels/`).

## Directory Overview

- **Root configuration**: `mod.desc`, `init.con`, `gamelogicinit.con`, `clientarchives.con`, and `serverarchives.con` define mod metadata, startup occlusion/recoil/movie settings, global ticket/supply-drop defaults, and archive mount manifests.
- **Gameplay, AI, and scripting**:
    - `ai/`: Low-level `.ai` bot behaviors (`aibehaviours_*.ai`, `aidefault.ai`, `aipathfinding.ai`) and the `esai/` framework (`core/`, `strategy/`, `plugin/`, `docs/`).
    - `factions/`: Faction initialization templates, compiled configs, spawners, spawnkits, snow effects, and night muzzleflashes.
    - `python/`: Server-side **Python 2.7** game logic (`game/`), third-party libs (`external/`), mock typings (`typings/host.py`, `typings/_fake.py`), and unit tests (`unit_tests/standalone_tests.py`).
- **Source content**: `objects/`, `levels/`, `common/`, `fonts/`, `localization/`, `menu/`, `movies/`, `shaders/`, `shaders_high/`, `shaders_low/`, and `assets/`.
- **Packed runtime archives**: `content/` holds `*_client.zip` and `*_server.zip` archives mounted via `clientarchives.con` and `serverarchives.con` (including `vars/lowShaders` selection).
- **Engine and binaries**:
    - `core/`: `PRBF2.exe`, `PRBF2_r.exe`, `PRBF2_w32ded.exe`, `rhooks.dll`, `AIDLL*.dll`, `BF2Audio*.dll`, `RendDX9*.dll`, `pylib-2.7.12.zip`, `pylib-2.3.4.zip`, and server launchers (`start_prbf2_w32ded.bat`, `start_pr.sh`).
    - `bin/`: `bin32/`, `bin64/`, `PRMumble/`, `PRMurmur/`, `Assets/`, and `PRServerUpdater`.
- **Build, settings, and logs**: `prbuild_output/` (duplicate-object reports), `settings/` (`maplist.con`, `serversettings.con`, `Controls.con`, `Usersettings.con`, `bans.sqlite3`, `python_errors_vRepo.log`), `Logs/`, and root `RealityScript.log` / `Profile_BF2Engine_initEngine.txt`.

## Editable vs Generated Files

Never hand-edit generated or packed outputs:

- **Edit `factions/faction_init.buildtemplate`**, not `factions/faction_init.con`. Regenerate `faction_init.con` with **PRBuild**.
- **Edit unpacked source folders** (`objects/`, `common/`, `factions/`, `menu/`, `shaders*`), not `.zip` archives inside `content/`.
- **Edit `.py` sources**, not compiled `*.pyc` files in `python/game/`.
- **Treat `prbuild_output/` reports** (`FindDuplicateObjects-Core.txt`, `FindDuplicateObjects-Levels.txt`) as read-only PRBuild audit artifacts.
- **Expect `python/unit_tests/testlist.py`** to be overwritten when PRBuild runs unit tests.

## Shaders and Archive Parity

- HLSL shaders (`.fx`, `.fxh`, `.mfx`) target Direct3D 9 / Shader Model 3.0.
- `clientarchives.con` mounts `content/shaders_client.zip` plus either `shaders_low_client.zip` or `shaders_high_client.zip` depending on `vars/lowShaders`. Keep shared edits synchronized across `shaders/`, `shaders_high/`, and `shaders_low/`.

## AI and ESAI Rules

- Behavioral priority (`aiSettings.setVehicleBehaviour`): **lower numeric value = higher priority**.
- Modifier priority (`aiSettings.setBehaviourModifier`): time-slicing fallback where **lower numeric value = examined more frequently** during processing starvation.
- ESAI strategy sets (`ai/esai/strategy/`): select based on capture point (CP) count and map layout rather than geographic size; start with `mediumMap` when testing.

## Local Launch and Safety Rules

- `core/start_prbf2_w32ded.bat` and `core/start_pr.sh` default to `+modPath mods/pr`. Adjust to `mods/pr_repo` when testing directly from the repository working copy.
- Do not delete, modify, or commit `.svn` directories (remember `levels/` has its own nested `.svn` working copy).
- Avoid overwriting local runtime files (`settings/Controls.con`, `settings/Usersettings.con`, `settings/serversettings.con`, `settings/bans.sqlite3`) unless explicitly requested.
- Check `FindBad3dSounds.exe` in the repository root when validating 3D sound assets.
