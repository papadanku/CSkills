# Console Objects: Object, Networkables, and Ragdolls

## objectDrawer.*

- `collectPlanesDistance float` -> float
- `drawDebugPlanes bool` -> bool
- `faceForwardThreshold float` -> float
- `showCullStats bool` -> bool
- `useExactTest bool` -> bool
- `useOcclusion bool` -> bool

## object.*

- `absolutePosition Vec3` -> Vec3
- `absolutePositionSecondary Vec3` -> Vec3
- `absoluteTransformation Mat4` -> Mat4
- `addAbsolutePoint` -> void
- `attenuationRange1 float` -> float
- `attenuationRange2 float` -> float
- `color Vec3` -> Vec3
- `coneAngle1 float` -> float
- `coneAngle2 float` -> float
- `direction Vec3` -> Vec3
- `disableChildren bool` -> bool
- `fov float` -> float
- `geometry.color Vec4` -> Vec4
- `geometry.GenerateLightmapForThisInstance bool` -> bool
- `geometry.loadMesh std::string` -> void
- `geometry.subGeometry int` -> int
- `geometry.subGeometryCount` -> int
- `geometry.technique std::string` -> std::string
- `geometry.template` -> IGeometryTemplate\*
- `getControlPointId` -> int
- `getLightSourceMask` -> int
- `getVisibleTeam` -> int
- `group int` -> int
- `hasCollision bool` -> bool
- `hasUpdate bool` -> bool
- `HDRIntensity float` -> float
- `initGrid Vec2 Vec2 int` -> void
- `isInGrid bool` -> bool
- `isOvergrowth bool` -> bool
- `isSaveable bool` -> bool
- `isVisible bool` -> bool
- `layer int` -> int
- `name std::string` -> std::string
- `notInAI bool` -> bool
- `rotation Vec3` -> Vec3
- `rotationSecondary Vec3` -> Vec3
- `scale Vec3` -> Vec3
- `setActive bool` -> void
- `setAsSkyLight` -> void
- `setControlPointId int` -> void
- `setIsDisabledRecursive bool` -> void
- `setIsInTweakModeRecursive bool` -> void
- `setIsSaveableRecursive bool` -> void
- `setIsVisibleRecursive bool` -> void
- `setLightSourceMask int` -> void
- `setTeam int` -> void
- `setVisibleTeam int` -> void
- `spawnOffset Vec3` -> Vec3
- `team int` -> int
- `template` -> const IObjectTemplate\*
- `togglePause` -> void

## Object.*

- `active world::IObject_ptrproxy` -> world::IObject_ptrproxy
- `create world::IObjectTemplate_ptrproxy Vec3 Vec3` -> world::IObject_ptrproxy
- `delete world::IObject_ptrproxy` -> void
- `deleteAll` -> std::string
- `forceStart world::IObject_ptrproxy` -> void
- `forceStop world::IObject_ptrproxy` -> void
- `getGroundPos Vec3` -> Vec3
- `info world::IObject_ptrproxy` -> std::string
- `list` -> std::string
- `listObjectsOfTemplate world::IObjectTemplate_ptrproxy` -> std::string
- `loadAll std::string` -> bool
- `printScript world::IObject_ptrproxy` -> std::string
- `saveAll std::string` -> bool
- `setObjectToGround world::IObject_ptrproxy` -> Vec3
- `start world::IObject_ptrproxy` -> void
- `stop world::IObject_ptrproxy` -> void

## Object

- `objectManager.drawStats int` -> int

## networkableInfo.*

- `createNewInfo std::string` -> void
    - Used in objects `Networkables.con`
    - Creates a custom `NetworkableInfo`
    - Use with `NetworkableInfo.setPredictionMode` etc
- `deleteInfo std::string` -> void
- `setBasePriority float` -> void
- `setForceNetworkableId bool` -> void
- `setIsUnique bool` -> void
- `setPredictionMode PredictionMode` -> void
    `NetworkableInfo.setPredictionMode`

## Networkables

- `network.globalPredictionMode PredictionMode` -> PredictionMode

## Ragdoll (ragDoll.*)

- `active bool` -> void
- `addAngularConstraint int int int` -> void
- `addBone int int` -> void
- `addCapsuleCollision int int` -> void
- `addConstraint int int` -> void
- `addDihedralAngleConstraint int int int` -> void
- `addDistanceLessThanConstraint int int float` -> void
- `addForce int Vec3` -> void
- `addJointConstraint int int` -> void
- `addParticle int float` -> void
- `drawConstraints bool` -> void
- `gravity float` -> void
- `linkMode int int` -> void
- `lockBone int int` -> void
- `removeConstraint int int` -> void
- `reset` -> void
- `save` -> void
- `setParticleCollisionCriteria float float` -> void
- `skeleton std::string` -> void
- `toSkeleton int int int` -> void
