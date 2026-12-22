# Console ObjectTemplate (cockpitSubGeom to detonation.flashbangAdditiveGlowMaxHoldTime) (objectTemplate.*)

- `cockpitSubGeom U32` -> U32
- `collision.bouncing bool` -> bool
- `collision.hasCollisionEffect bool` -> bool
- `collision.maxStickAngle float` -> float
- `collision.replenishingStrength float` -> float
- `collision.replenishingType ReplenishingType` -> ReplenishingType
- `collision.restoreHP float` -> float
- `collision.resurrectDamage float` -> float
- `collision.stickToStaticObjects bool` -> bool
- `collision.stickToTerrain bool` -> bool
- `collision.stickToVehicles bool` -> bool
- `collisionEffectName std::string` -> std::string
- `collisionEnable bool` -> bool
- `collisionGroups U32` -> U32
- `collisionMesh std::string` -> void
- `collisionMesh std::string` -> std::string
- `collisionPart int` -> int
- `collisionSpeedAlongNormal float` -> float
- `collisionSpeedAlongPlane float` -> float
- `collisionStartRadius float` -> float
- `color Vec3ColorFloatIntensity` -> Vec3ColorFloatIntensity
- `color Vec3ColorFloat` -> Vec3ColorFloat
- `color1 Vec3ColorFloatIntensity` -> Vec3ColorFloatIntensity
- `color2 Vec3ColorFloatIntensity` -> Vec3ColorFloatIntensity
- `colorBlendGraph Vec4` -> Vec4
- `coneAngle1 float` -> float
- `coneAngle2 float` -> float
- `coneDirection Vec3` -> Vec3
- `coneInnerAngle float` -> float
- `coneOuterAngle float` -> float
- `coneOuterVolume float` -> float
- `constantForce float` -> float
- `constantRpm bool` -> bool
- `continousRotationSpeed Math::Vec3` -> Math::Vec3
- `controlPointId int` -> int
- `ControlPointId U32` -> U32
- `controlPointName std::string` -> std::string
- `controlsCategory dice::hfe::world::VehicleCategory` -> dice::hfe::world::VehicleCategory
- `coolDownPerSec float` -> float
- `coolingFactor float` -> float
- `copyLinksCount int` -> int
- `create std::string std::string` -> IObjectTemplate\*
- `createComponent std::string` -> void
- `createdInEditor bool` -> bool
- `createInvisible bool` -> bool
    - Creates the object as invisible.
    - Collisions and Functions still work.
    - Tested on the `at_mine`
- `createNotInGrid bool` -> bool
- `createVisibleInEditor bool` -> bool
- `crewKitIndex int` -> int
    - `kits.con` (example: `gb82_pilot.con`)
    - Defines what Geom to use for the kit.
    - Looks up the Geom1 etc in the `.skinnedmesh`, which is located in the Meshes folder. For example, arg82/Meshes/arg82_kits1.skinnedmeshes.
    - Open with BfMeshViewer to know what each number looks like.
- `crosshairFireTime float` -> float
- `cullRadiusScale float` -> float

    Used in Weapons, Vehicle, Statics etc.

- `CVMChase bool` -> bool
    - Vehicle `.tweak` files
    - Used to set at what distance the object is culled from display.
    - Each number represents a distance of 25m.
    - For example: `ObjectTemplate.cullRadiusScale 6` - VD of 150m
- `CVMExternTrace bool` -> bool

    Vehicle `.tweak` files

- `CVMFlyBy bool` -> bool

    Vehicle `.tweak` files

- `CVMFrontChase bool` -> bool

    Vehicle `.tweak` files

- `CVMInside bool` -> bool

    Vehicle `.tweak` files

- `CVMNose bool` -> bool

    Vehicle `.tweak` files

- `CVMTrace bool` -> bool

    Vehicles `.tweak` files

- `cycles int` -> int
- `damage float` -> float
- `damagedAmbientSoundLimit float` -> float
- `damageForBeingOutSideWorld float` -> float
- `damageMandownSoldiers bool` -> bool
- `damageOwner bool` -> bool
- `damageSpeed float` -> float
- `damageWhenLost float` -> float
- `dampenSprintRotationalForceInAirMod float` -> float
- `dampHorizontalVel float` -> float
- `dampHorizontalVelFactor float` -> float
- `damping float` -> float
- `deAcceleration Math::Vec3` -> Math::Vec3
- `debugAutoRotate bool` -> bool
- `debugForceGearUp bool` -> bool
- `decalTextureName std::string` -> std::string
- `decreaseAngleToZero bool` -> bool
- `decreaseAngleToZeroSpeed float` -> float
- `decreaseAngleToZeroVerticalVel float` -> float
- `defaultAngleOfAttack float` -> float
- `defaultWeaponIndex int` -> int
- `degradeDropStrength float` -> float
- `degradeThrowStrength float` -> float
- `degradeThrowStrength2 float` -> float
- `delay RandomDistribution` -> RandomDistribution
- `delayBeforeCycle float` -> float
- `delayBeforeEnd float` -> float
- `delayBeforeStart float` -> float
- `delayToUse float` -> float
- `delete world::IObjectTemplate_ptrproxy` -> void
- `deleteComponent std::string` -> void
- `deployAnimationTime float` -> float
- `destroyableWindowsTemplate std::string` -> std::string
- `destroyOnExit bool` -> bool
- `destroyWhenEmptyStorage bool` -> bool
- `detonateAfterProjectileStopped bool` -> bool
- `detonateAfterProjectileStoppedMinSpeed float` -> float
- `detonation.allowFriendlyFireDetonation bool` -> bool
- `detonation.detectionRadius float` -> float
- `detonation.detonateDistanceToTarget float` -> float
- `detonation.detonateOnWaterCollision bool` -> bool
- `detonation.effectRotation Vec3` -> Vec3
- `detonation.endEffectTemplate std::string` -> std::string
- `detonation.explosionConeAngle float` -> float
- `detonation.explosionDamage float` -> float
- `detonation.explosionForce float` -> float
- `detonation.explosionInnerConeRadius float` -> float
- `detonation.explosionLineOfSightMinimumDamage float` -> float
- `detonation.explosionMaterial int` -> int
- `detonation.explosionRadius float` -> float
- `detonation.explosionSoldierLineOfSight float` -> float
- `detonation.explosionSoldierLineOfSightHealRate float` -> float
- `detonation.explosionSoldierLineOfSightTimer float` -> float
- `detonation.explosionYMod float` -> float
- `detonation.flashbangAdditiveGlowMaxAlpha float` -> float
- `detonation.flashbangAdditiveGlowMaxHealTime float` -> float
- `detonation.flashbangAdditiveGlowMaxHoldTime float` -> float
