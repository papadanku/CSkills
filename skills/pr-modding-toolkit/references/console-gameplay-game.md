# Console Gameplay: Game Commands

## game (game.*)

- `allowToggleFullscreen bool` -> bool
- `lockFps int` -> int

    Sets a fps cap, makes it so that the fps can't go higher than the given number.

- `radioMessage TargetChannel std::string` -> void
- `sayAll std::string` -> void
- `sayTeam int std::string` -> void
- `simulationRate int` -> int
    - `HudElementsDemoRecComm.con`
    - In Battlerecorder it sets the speed for the decrease speed and increase speed buttons.
    - Can be increased, though some users report no difference as it is dependent on the Demo FPS (Default is 30 settings must be recorded higher something like 60) and Game FPS
- `toggleFullscreen` -> void
    - ~ Console
    - Toggles Full-Screen and Windowed mode
    - It will give you the nasty side-effect of seethrough terrain that would need the client to disconnect and reconnect to fix.
- `unload` -> bool

## gameLogic (gameLogic.*)

- `AddInvalidDropVehicleObject std::string bool` -> void
- `becomeSquadLeader bool` -> bool
- `createObject std::string` -> void
- `damageForBeingOutSideWorld float` -> float
- `defaultLevel std::string` -> std::string
- `defaultTimeToNextAIWave float` -> float
- `enableVoHelp bool` -> bool
    - Enables the Voice Over Tips feature from vBF2.
    - Uses `prhelp.utxt` in localization for std::strings/anything with HUD_HELP definitions
    - HudElementsHelp.con in Menu for the size, color, fade in time, create more messages and VoiceMessages_Help.con for voiceovers
- `extraUAVVehicleFlightHeight float` -> float
- `feslEnvironment int` -> int
- `getBeforeSpawnCameraDirection` -> Vec3
- `getBeforeSpawnCameraPosition` -> Vec3
- `getDefaultNumberOfTickets U32` -> U32
- `getDefaultNumberOfTicketsEx U32 U32` -> U32
- `getNumberOfTickets U32` -> U32
- `getTeamDropVehicle int` -> std::string
- `getTeamLanguage int` -> std::string
- `getTeamName int` -> std::string
- `getTicketLossAtEndPerMin` -> float
- `getTicketLossPerMin U32` -> float
- `hitIndicationThreshold float` -> float
- `maximumLevelViewDistance float` -> float
- `messages.addHelpMessage std::string std::string` -> int
- `messages.addMessage std::string` -> int
- `messages.addRadioFilter std::string std::string` -> int
- `messages.addRadioVoice std::string std::string std::string` -> int
- `messages.playHelpMessage std::string` -> int
- `messages.playRadioMessage int std::string std::string` -> int
- `messages.setVolumes float float` -> void
- `noVehiclesOmit std::string` -> void
- `outputPlayerStats bool` -> bool
- `printCameraCoordToConsole` -> void
- `refreshTriggerables` -> void
- `remoteCommand int int int` -> bool
- `reset` -> void
- `roundNr int` -> int
- `setAirMouseInverted bool` -> void
- `setAirMouseSensitivity float` -> float
- `setBeforeSpawnCamera Vec3 Vec3` -> void
- `setDefaultNumberOfTickets U32 U32` -> void
- `setDefaultNumberOfTicketsEx U32 U32 U32` -> void
- `setDropVehicleDeviationRadius int int` -> void
- `setKit int KitType std::string` -> void
- `setNumberOfTickets U32 U32` -> void
- `setNumDropVehiclesForTeam int int` -> void
- `setTeamDropVehicle int std::string` -> void
- `setTeamFlag int std::string` -> void
- `setTeamLanguage int std::string` -> void
- `setTeamName int std::string` -> void
- `setTicketLossAtEndPerMin float` -> void
- `setTicketLossPerMin U32 float` -> void
- `spawnAtCameraPosition bool` -> bool
- `spawnObjectSpeed float` -> float
- `spawnPlayers bool` -> bool
- `supplyDropHeight float` -> float
- `supplyDropNumSecsToLive float` -> float
- `teleport` -> void
- `teleportCameraTo Vec3` -> void
- `teleportTo Vec3` -> void
- `timeAllowedOutSideWorld float` -> float
- `timeToNextAIWave float` -> float
- `togglePause` -> void

    Console ~ Command

    Pauses the game. Pressing `P` in COOP and Local does the same thing.

- `vehicleDropHeight float` -> float

## gameServerSettings (gameServerSettings.*)

- `setAdminScript std::string` -> void
- `setAllowNATNegotation bool` -> void
- `setAutoBalanceTeam bool` -> void
- `setAutoRecord bool` -> void
- `setAutoRecordRounds int` -> void
- `setCommunityLogoURL std::string` -> void
- `setCoopBotCount int` -> void
- `setCoopBotDifficulty float` -> void
- `setCoopBotRatio float` -> void
- `setDemoDownloadURL std::string` -> void
- `setDemoHook std::string` -> void
- `setDemoIndexURL std::string` -> void
- `setEndDelay int` -> void
- `setFriendlyFireWithMines bool` -> void
- `setGameMode std::string` -> void
- `setGameSpyPort int` -> void
- `setInterfaceIP std::string` -> void
- `setInternet bool` -> void
- `setManDownTime float` -> void
- `setMaxPlayers int` -> void
- `setMinPlayersForVoting int` -> void
- `setNoVehicles float` -> void
- `setPassword std::string` -> void
- `setPunishTeamKills bool` -> void
- `setRoundsPerMap int` -> void
- `setScoreLimit int` -> void
- `setServerName std::string` -> void
- `setSoldierFF int` -> void
- `setSoldierSplashFF int` -> void
- `setSpawnTime float` -> void
- `setSponsorLogoURL std::string` -> void
- `setSponsorText std::string` -> void
- `setStartDelay int` -> void
- `setSvPunkBuster bool` -> void
- `setTeamRatio float` -> void
- `setTeamVoteOnly bool` -> void
- `setTicketRatio int` -> void
- `setTimeBeforeRestartMap float` -> void
- `setTimeLimit int` -> void
- `setVehicleFF int` -> void
- `setVehicleSplashFF int` -> void
- `setVoipBFClientPort int` -> void
- `setVoipBFServerPort int` -> void
- `setVoipEnabled bool` -> void
- `setVoipQuality int` -> void
- `setVoipServerPort int` -> void
- `setVoipServerRemote bool` -> void
- `setVoipServerRemoteIP std::string` -> void
- `setVoipSharedPassword std::string` -> void
- `setVoteTime int` -> void
