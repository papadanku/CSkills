# Console Matchmaking: Local, Maplist, Profile, and Scoring

## localPlayer.*

- `commanderSelectDelay float` -> float
- `firstCommanderSelectDelay float` -> float

## localProfile.*

- `addDemoBookmark std::string std::string std::string` -> void
    Adds a bookmark to a battlerecorder demo
- `save` -> bool
- `setEmail std::string` -> std::string
    Sets or shows the email adress of the current profile
- `setGamespyNick std::string` -> std::string
    Sets or shows the gamespy login name of the current profile
- `setName std::string` -> std::string
    Sets or shows the name for the current profile
- `setNick std::string` -> std::string
    Sets or shows the nickname for the current profile
- `setNumTimesLoggedIn int` -> int
- `setPassword std::string` -> std::string
    Sets or shows the password for the current profile
- `setTotalPlayedTime float` -> void

## Maplist (maplist.*)

- `append std::string std::string int` -> bool
- `clear` -> bool
- `configFile std::string` -> std::string
- `currentMap` -> int
- `insert int std::string std::string` -> bool
- `list` -> std::string
- `load` -> bool
- `mapCount` -> int
- `remove int` -> int
- `save` -> bool

## Profile (profile.*)

- `activateCharacterProfile std::string` -> bool
- `activatePlayerProfile std::string` -> bool
- `activeCharacterProfile std::string` -> std::string
- `activeMod std::string` -> std::string
- `activePlayerProfile std::string` -> std::string
- `addCharacterProfile std::string` -> bool
- `addModSetting std::string` -> bool
- `applySettings` -> void
- `createPlayerProfile std::string` -> bool
- `defaultKit int` -> int
- `getIndexForKit std::string int` -> void
- `playerName std::string` -> std::string
- `rank int` -> int
- `setIndexForKit std::string int int` -> void
- `tagIcon std::string` -> std::string
- `tagText std::string` -> std::string
- `visualUnlockLevel int` -> int

## reservedSlots.*

- `addNick std::string` -> void
- `clear` -> void
- `configFile std::string` -> std::string
- `list` -> std::string
- `load` -> bool
- `removeNick std::string` -> void
- `save` -> bool

## scoreboard.*

- `setToggleShow int` -> void
- `singleClick int` -> void

## scoreManager.*

- `ammo int` -> int
- `ammoScoreLimit float` -> float
- `assistKill int` -> int
- `controlPointCapture int` -> int
- `death int` -> int
- `driverPassenger int` -> int
- `flagCapture int` -> int
- `flagReturn int` -> int
- `heal int` -> int
- `healScoreLimit float` -> float
- `inDirectKill int` -> int
- `kill int` -> int
- `objective int` -> int
- `repair int` -> int
- `repairScoreLimit float` -> float
- `soldierRevive int` -> int
- `teamDamage int` -> int
- `teamDamageLimit float` -> float
- `teamVehicleDamage int` -> int
- `teamVehicleDamageLimit float` -> float
- `TK int` -> int
- `vehicleRevive int` -> int

