# Console Gameplay: Combat Area, Ingame, Spawn Manager, and Physics

## combatArea.*

- `active std::string` -> void
- `addAreaPoint Vec2` -> void
- `create std::string` -> void
- `deleteActiveCombatArea` -> void
- `getActiveCombatAreaName` -> std::string
- `inverted bool` -> bool
- `layer int` -> int
- `max Vec2` -> Vec2
- `min Vec2` -> Vec2
- `team int` -> int
- `usedByPathFinding bool` -> bool
- `vehicles int` -> int
    Controls what kind of vehicle is effected by the combat zone. This can be used for crating an extra large, separate combat zone around the base combat zone only for jets, to give them a much larger area to fly in and when you hop into a jet, you can still see the base combat zone, but the area between the base and the jet combat zone will be 1/2 transparent. When hand coding this, the values are:
    - VehicleType 0: `Land`
    - VehicleType 1: `Sea`
    - VehicleType 2: `Planes`
    - VehicleType 3: `Choppers`
    - VehicleType 4: `All`
    - VehicleType 5: `Planes & Choppers`

## combatAreaManager.*

- `addVehicleDamage world::VehicleCategory float` -> void
- `addVehicleTimer world::VehicleCategory float` -> void
- `damage float` -> float
- `timeAllowedOutside float` -> float
- `use bool` -> void

## InputDevices.*

- `setAxisScale InputDeviceFlags InputDeviceAxes float` -> bool
- `setInvertAxis InputDeviceFlags InputDeviceAxes bool` -> bool

## levelsList.*

- `setVoteMapShow int` -> void
- `singleClick int` -> void

## Ingame

- `ingameHelp.showIngameHelp std::string float` -> void
- `itemSelection.setReverseItems bool` -> void

## Spawn Manager (spawnManager.*)

- `commitSuicide` -> void
- `listSpawnGroups` -> void
- `selectNextUnlock int` -> void
- `setPlayerKit int` -> void
- `setPlayerTeam int` -> void
- `toggleMembers bool` -> void

## Physics (physics.*)

- `airDensityZeroAtHeight float` -> float
- `gravity float` -> float
- `listProperties` -> std::string
- `wind Vec3` -> Vec3
