# Console Settings: Controls, Video, General, and Manager

## Control Map (controlMap.*)

- `addAxisToAxisMapping int InputDeviceFlags InputDeviceAxes` -> void
- `addAxisToTriggerMapping int int InputDeviceFlags` -> void
- `addButtonAndKeyToAxisMapping int InputDeviceFlags InputDeviceButtons` -> void
- `addButtonsToAxisMapping int InputDeviceFlags InputDeviceButtons` -> void
- `addButtonToTriggerMapping int InputDeviceFlags InputDeviceButtons` -> void
- `addKeyAndButtonToAxisMapping int InputDeviceFlags InputDeviceKeys` -> void
- `addKeysToAxisMapping int InputDeviceFlags InputDeviceKeys` -> void
- `AddKeyToTriggerMapping int InputDeviceFlags InputDeviceKeys` -> void
- `create std::string` -> void
- `deleteControlMap std::string` -> void
- `dump` -> void
- `InvertMouse bool` -> bool
- `keyboardSensitivity float` -> float
- `mouseSensitivity float` -> float
- `setActive std::string` -> void
- `setAxisScale io::InputDeviceAxes float` -> void
- `setButtonFallTime float` -> void
- `setButtonRiseTime float` -> void
- `setDoubleTapTime float` -> void
- `setPitchFactor float` -> void
- `setYawFactor float` -> void

## General Settings (generalSettings.*)

- `addFavouriteServer std::string int std::string` -> void
- `addServerHistory std::string int std::string` -> void
- `setAllowPunkBuster bool` -> void
- `setAutoReady bool` -> void
- `setAutoReload bool` -> void
- `setBFTVSaveDirectory std::string` -> void
- `setBotSkill float` -> void
- `setBuddytagColor int int int` -> void
- `setConfirmQuit bool` -> void
- `setConnectionType int` -> void
- `setCrosshairColor int int int` -> void
- `setHUDTransparency float` -> void
- `setItemSelectionReverseItems bool` -> void
- `setLCDDisplayModes bool` -> void
- `setMapIconAlphaTransparency float` -> void
- `setMaxBots int` -> void
- `setMaxBotsIncludeHumans bool` -> void
- `setMinimapRotate bool` -> void
- `setMinimapTransparency float` -> void
- `setNumRoundsPlayed int` -> void
- `setOutOfVoting bool` -> void
- `setPlayedVOHelp std::string` -> void
- `setServerFilter std::string` -> void
- `setSortKey std::string` -> void
- `setSortOrder int` -> void
- `setSquadtagColor int int int` -> void
- `setToggleFilters int` -> void
- `setUseAdvancedServerBrowser bool` -> void
- `setUseBots bool` -> void
- `setViewIntroMovie bool` -> void

## Global Settings (globalSettings.*)

- `setDefaultUser std::string` -> void
- `setNamePrefix std::string` -> void

## Settings Manager (SettingsManager.*)

- `boolGet std::string` -> bool
- `boolSet std::string bool` -> bool
- `floatGet std::string` -> float
- `floatSet std::string float` -> bool
- `intGet std::string` -> int
- `intSet std::string int` -> bool
- `std::stringGet std::string` -> std::string
- `std::stringSet std::string std::string` -> bool
- `U32Get std::string` -> U32
- `U32Set std::string U32` -> bool

## Video Settings (videoSettings.*)

- `setAntialiasing std::string` -> void
- `setDynamicLightingQuality int` -> void
- `setDynamicShadowsQuality int` -> void
- `setEffectsQuality int` -> void
- `setGeometryQuality int` -> void
- `setLightingQuality int` -> void
- `setResolution std::string` -> void
- `setTerrainQuality int` -> void
- `setTextureFilteringQuality int` -> void
- `setTextureQuality int` -> void
- `setVideoOptionScheme int` -> void
- `setViewDistanceScale float` -> void
