# Console ObjectTemplate (engineType to healSpeed) (objectTemplate.*)

- `engineType int` -> int
    - What kind of vehicle the engine is for.
    - Car, tank, plane, ship, or helicopter.
- `entryRadius float` -> float
- `events int` -> int
- `exitSpeedMod float` -> float
- `fadeInFactor float` -> float
- `fadeOutFactor float` -> float
- `fire.addBarrelName std::string` -> void
- `fire.addFireRate int` -> void
    - Used in Weapons and Vehicle `.tweak`
    - Defines the fire mode selector. You can add three lines max of each one.
    - 0: `Single`
    - 1: `Burst`
    - 2: `Auto`
- `fire.addTimeEvent WeaponTrigger WeaponAction float` -> void
- `fire.altFireInput io::PlayerInputMap` -> io::PlayerInputMap

    Which PlayerInput map to use for the right-click function. Usually `PIAlt`

- `fire.batchSize int` -> int
- `fire.burstSize int` -> int
- `fire.busyUntilButtonRelease bool` -> bool
- `fire.detonatorObject std::string` -> std::string
- `fire.dropLod int` -> int
- `fire.dropWeaponAfterFiringDelay float` -> float
- `fire.dropWeaponAfterReloadDelay float` -> float
- `fire.fireInCameraDof bool` -> bool
- `fire.fireInCameraDofLocked bool` -> bool
- `fire.fireInput io::PlayerInputMap` -> io::PlayerInputMap
- `fire.fireLaunchDelay float` -> float
- `fire.fireLaunchDelaySoft float` -> float
- `fire.fireStartDelay RandomDistribution` -> RandomDistribution
- `fire.hideLod int` -> int
- `fire.hideWeaponAfterFiringDelay float` -> float
- `fire.hideWeaponAfterReloadDelay float` -> float
- `fire.ignoreFireButton io::PlayerInputMap` -> io::PlayerInputMap
- `fire.isBarrel std::string` -> bool
- `fire.maxProjectilesInWorld int` -> int
    - The max amount of projectiles in the weapon that can be set before the engine cleans up each one.
    - If the limit is 10, deploying one any further will delete an existing projectile.
    - Used for explosives, mines, and maybe bullets.
- `fire.onlyFireWhenProne bool` -> bool

    Restricts the weapon to fire only when prone.

    Though when firing during prone, a player can then stand and run to deploy an explosive for example. FH2 uses these for the machine gunner kits

- `fire.projectileStartPosition Vec3` -> Vec3

    Position in X/Y/Z from the crosshair or PCO from where the projectile will launch.

- `fire.projectileStartRotation Vec3` -> Vec3
- `fire.pullbackTime float` -> float
- `fire.radioMessageDelay float` -> float
- `fire.randomRotationSpeed float` -> float
- `fire.removeBarrelName std::string` -> void
- `fire.roundsPerMinute int` -> int
    - Used in GenericFirearms (Weapons, Projectiles)
    - The rate of fire, measured in Rounds Per Minute (RPM).
    - Must be dividable by 1800.
    - Check: http://researchmaniacs.com/Math/Divisible-By/What-is-1800-divisible-by.html
- `fire.showWeaponAfterReloadDelay float` -> float
- `fire.timeToReachMaxStrengthSlow float` -> float
- `fire.toggleWeaponTime float` -> float
- `fire.triggerChargesTime float` -> float
- `fire.useDummyProjectiles bool` -> bool
- `fixAxisSpring bool` -> bool
- `flagTemplateTeam0 std::string` -> std::string
- `flagTemplateTeam1 std::string` -> std::string
- `flagTemplateTeam2 std::string` -> std::string
- `flapLift float` -> float
- `flicker float` -> float
- `floaterMod float` -> float
- `floatMaxLift float` -> float
- `floatMinLift float` -> float
- `follow.changePitch float` -> float
- `follow.changeYaw float` -> float
- `follow.maxPitch float` -> float
- `follow.maxYaw float` -> float
- `follow.minDist float` -> float
- `followStiffness float` -> float
- `force float` -> float
- `forceSustainedFire bool` -> bool
- `forceToWaterSurface bool` -> bool
- `ForSoldierOnly bool` -> bool
- `fov float` -> float
- `gasCloudDamage float` -> float
- `gasCloudRadiusTime float` -> float
- `gasCloudType geom::GasCloudType` -> geom::GasCloudType
- `gasMaskSprintFactor float` -> float
- `gearChangeTime float` -> float
- `gearDown float` -> float
- `gearDownDelay float` -> float
- `gearDownHeight float` -> float
- `gearDownSpeed float` -> float
- `gearUp float` -> float
- `gearUpDelay float` -> float
- `gearUpHeight float` -> float
- `gearUpSpeed float` -> float
- `geometry std::string` -> std::string
- `geometry.dropGeom int` -> int
- `geometry.kit int` -> int
- `geometry1P std::string` -> void
- `geometry3P std::string` -> void
- `geometryPart int` -> int
- `getHeatBarType` -> int
- `getPosition int` -> Math::Vec3
- `getRotation int` -> Math::Vec3
- `getTemplate int` -> std::string
- `globalEffectLevel float` -> float
- `gravity float` -> float

    Sets the gravity for the map. Can use minus values as well

- `gravityGraph Vec4` -> Vec4
- `gravityModifier float` -> float
    - Sets the gravity for the vehicle.
    - Can use minus values as well which makes the projectile go upwards
- `gravityModifier RandomDistribution` -> RandomDistribution
- `gravityModifierOverTime OverTimeDistribution` -> OverTimeDistribution
- `grip PhysicsGripFlags` -> PhysicsGripFlags
    - Set only for wheels.
    - Roll grip for wheels that are not powered.
    - Engine grip for wheels that are powered.
    - Engine dummy grip for wheel you want to make looking like they are powered, but actually aren't.
- `groundContactVolume float` -> float
- `group U32` -> U32
- `halfVolumeDistance float` -> float
- `handleCollisionSpeed float` -> float
- `hasAltEffect bool` -> bool
- `hasCollisionPhysics bool` -> bool
    - Check for all objects that has a collision mesh.
    - Allows it to be hit by both bullets, players, and vehicles
- `HasGreyCapturingState bool` -> bool
- `hasMobilePhysics bool` -> bool

    Check for objects and parts that can move.

- `hasOnTimeEffect bool` -> bool
- `hasOverDamage bool` -> bool
- `hasPartner bool` -> bool
- `hasPointPhysics bool` -> void
- `hasRelativeOffset bool` -> bool
- `hasResponsePhysics bool` -> void
- `hasRestrictedExit bool` -> bool
- `hasRotationalPointPhysics bool` -> void
- `HDRIntensity float` -> float
- `healSpeed float` -> float
