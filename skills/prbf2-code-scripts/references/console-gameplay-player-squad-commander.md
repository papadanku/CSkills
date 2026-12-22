# Console Gameplay: Player, Squad, Commander, and Radio

## commander.*

- `accept bool` -> void
- `artillery` -> void
- `commanderApply` -> void
- `commanderMutiny` -> void
- `commanderResign` -> void
- `satellite` -> bool
- `sendOrder int bool` -> void
- `supplies` -> bool
- `toggleArtilleryState` -> void
- `toggleSupplyState` -> void
- `toggleUAVState` -> void
- `toggleVehicleDropState` -> void
- `uav` -> bool
- `vehicleDrop` -> bool
- `zoomCommander` -> bool

## commanderInterface.*

- `selectOrder std::string` -> bool
- `setstd::stringMap std::string std::string std::string` -> void

## commanderMenu.*

- `deselect` -> void
- `doubleClick` -> void
- `rightClick` -> void
- `sendRadioMessage std::string TargetChannel` -> void
- `singleClick` -> void
- `vehicleDropReloadTime float` -> float

## Player.*

- `active IPlayer*` -> IPlayer\*
- `create std::string std::string` -> IPlayer\*
- `list` -> std::string
- `listPlayerClasses` -> std::string
- `saveAll std::string` -> bool

## player.*

- `isAi bool` -> bool
- `isAlive bool` -> bool
- `isNetwork bool` -> bool
- `kit int` -> int
- `moveTo Vec3` -> std::string
- `name` -> std::string
- `pickup std::string` -> void
- `setFov float float` -> void
- `setVehicleWithInputId IObject_ptrproxy int` -> bool
- `spawnGroup int` -> int
- `team int` -> int
- `vehicle IObject_ptrproxy` -> IObject_ptrproxy

## squadInterface.*

- `selectOrder std::string` -> bool
- `setstd::stringMap std::string std::string std::string` -> void

## squadLeaderInterface.*

- `selectOrder std::string` -> bool
- `setstd::stringMap std::string std::string std::string` -> void

## squadLeader.*

- `sendOrder int bool` -> void
- `sendRequest int bool` -> void
- `sendRequestForOrder` -> void

## squadManager.*

- `changeSquadName std::string bool` -> void
- `joinSquad int` -> void
- `leaveSquad int` -> void
- `listSquadMembers int int` -> std::string
- `listSquads int` -> std::string
- `makeMeCommander` -> void
- `popNextCommanderApplicant int` -> void

## squadMenu.*

- `applyInviteList` -> void
- `createSquad` -> void
- `doubleClickInvite` -> void
- `doubleClickNew` -> void
- `setShowInviteList bool` -> void
- `setSquadCreateSelect bool` -> void
- `setSquadNameSelect` -> void
- `singleClickInvite` -> void
- `singleClickNew` -> void
- `squadCreateLockToggle` -> void

## Squad

- `squad.leaveSquad` -> void

## radio.*

- `answer bool` -> void
- `callForAmmo` -> void
- `callForMedic` -> void
- `callForRepair` -> void
- `sendKitMessage` -> void
- `sendSpottedMessage bool world::VehicleType` -> void
- `setSpottedMenuActive` -> void

## radioInterface.*

- `selectOrder std::string` -> bool
- `setstd::stringMap std::string std::string std::string` -> void

## radioVehicleInterface.*

- `selectOrder std::string` -> bool
- `setstd::stringMap std::string std::string std::string` -> void

