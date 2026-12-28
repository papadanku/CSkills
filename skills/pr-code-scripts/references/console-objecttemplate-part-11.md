# Console ObjectTemplate (weaponHud.disableOnSprint to zRotationSnap) (objectTemplate.*)

- `weaponHud.disableOnSprint bool` -> bool
    - Used in Weapons and Vehicle `.tweak`
- `weaponHud.displaySelectOnActivation bool` -> bool
- `weaponHud.enableMouse bool` -> bool
- `weaponHud.enablePostProcessingOnGuiIndex int` -> int
    - Used in Weapons and Vehicle `.tweak`
    - Makes the GuiIndex have a black and white effect
    - Use with all `objectTemplate.postProcess.tv` code to adjust the TV effect
- `weaponHud.firstLockSound std::string` -> std::string

    The first lock sound that plays when there is a lock in progress on the jet

- `weaponHud.getShowOnCamMode int` -> bool
- `weaponHud.guiIndex int` -> int
    - Used in Weapons and Vehicle `.tweak`
    - Defines the Weapon General User Inferface Index to use like the repair bar
    - Gui Index is located in the `.con`\ s of `menu\\HUD\\HudSetup\\Vehicles`
- `weaponHud.hasFireRate bool` -> bool

    Used in Weapons and Vehicle `.tweak`

- `weaponHud.hasMag bool` -> bool
- `weaponHud.hasRangeFinder bool` -> bool
- `weaponHud.hudName std::string` -> std::string
- `weaponHud.maxVisualDeviation int` -> int
- `weaponHud.minVisualDeviation int` -> int
- `weaponHud.overheatSound std::string` -> std::string
    - Used in Weapons and Vehicle `.tweak`
    - For the overheat sound. Adding it makes the engine reference the `std::string` defined with `MenuSound.con`.
    - Usually it's `S_Weapon_Handheld_Overheat`
    - `S_Vehicle_Handheld_Overheat` but can be anything and custom ones can be used if needed
- `weaponHud.secondLockSound std::string` -> std::string
    - Used in Weapons and Vehicle `.tweak`
    - The second lock sound that plays when the lock has been set
- `weaponHud.selectIcon std::string` -> std::string
- `weaponHud.showAmmo bool` -> bool
- `weaponHud.ShowClips bool` -> bool
- `weaponHud.showInfo bool` -> bool
- `weaponHud.showOnCamMode int` -> int
- `weaponHud.specialAbilityIcon std::string` -> std::string
- `weaponHud.switchGuiOnCamera bool` -> bool
- `weaponHud.weaponIcon std::string` -> std::string
- `weaponType int` -> int
- `widnBlowTime float` -> float
- `windAffectionFactor float` -> float
- `windAgingFactor float` -> float
- `windBlowTime float` -> float
- `windDirection Vec3` -> Vec3
- `windFalloff float` -> float
- `windIsDynamic bool` -> bool
- `windowSizeVector Vec3` -> Vec3

    Used in Projectiles, Vehicles, Effect

- `windRadialFalloff float` -> float
- `windSpeed float` -> float
- `windSpeedAgeDistance float` -> float
- `windType std::string` -> std::string
- `wingLift float` -> float
    - Planes and Helis
    - How much speed will affect object lifting on control surface.
- `wingToRegulatorRatio float` -> float
- `workOnSoldiers bool` -> bool
    - Supply Objects
    - Allows the soldier to receive HP/Ammo depending on the type of supply set
- `workOnVehicles bool` -> bool
    - Supply Objects
    - Allows the vehicle to receive HP/Ammo depending on the type of supply set
- `worldFOV float` -> float
- `writeBinary std::string` -> void
- `writeZ bool` -> bool
- `yawSpeed float` -> float
- `ziplineSoldierHeight float` -> float
- `zoom.addZoomFactor float` -> void
- `zoom.allowUntoggledFire bool` -> bool
- `zoom.changeCameraId int` -> int
- `zoom.changeCameraViewMode CameraViewMode` -> CameraViewMode
- `zoom.changeFovDelay float` -> float
- `zoom.disableMuzzleWhenZoomed bool` -> bool
- `zoom.mouseSpeedMod float` -> float
- `zoom.onlyZoomWhenProne bool` -> bool
- `zoom.startCameraId int` -> int
- `zoom.startCameraViewMode CameraViewMode` -> CameraViewMode
- `zoom.useProjectileCamera bool` -> bool
- `zoom.zoomDelay float` -> float
- `zoom.zoomInput io::PlayerInputMap` -> io::PlayerInputMap
- `zoom.zoomLod int` -> int
- `zoom.zoomOutAfterFire bool` -> bool
- `zRotation RandomDistribution` -> RandomDistribution
- `zRotationSnap float` -> float
