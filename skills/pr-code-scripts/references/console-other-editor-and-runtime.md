# Console Other: Editor, Console, Demo, and Runtime Hosts

## Editor (Editor.*)

- `createNewLayer std::string` -> void
- `deleteAllLayers` -> void
- `deleteAllObjects` -> std::string
- `deleteObject world::IObject_ptrproxy` -> void
- `deleteTemplate world::IObjectTemplate_ptrproxy` -> void
- `getActiveLayer` -> std::string
- `getActiveLayerId` -> int
- `getActiveObject` -> world::IObject_ptrproxy
- `getActiveObjectTemplate` -> world::IObjectTemplate_ptrproxy
- `hideLayer std::string` -> void
- `listAllVehicles` -> std::string
- `listLayers` -> std::string
- `listMeshes` -> std::string
- `listObjects` -> std::string
- `listObjectsOfTemplate world::IObjectTemplate_ptrproxy` -> std::string
- `listTemplates std::string` -> std::string
- `listTextures` -> std::string
- `loadAllObjects std::string` -> bool
- `loadAllTemplatesAndObjects` -> bool
- `printObjectCreationScript world::IObject_ptrproxy` -> std::string
- `printTemplateCreationScript world::IObjectTemplate_ptrproxy` -> std::string
- `quickReloadActiveTemplate` -> void
- `quickReloadTemplate world::IObjectTemplate_ptrproxy` -> void
- `removeLayer std::string` -> void
- `renameLayer std::string std::string` -> void
- `saveAllEffects` -> void
- `saveAllObjects std::string` -> bool
- `saveAllSpawners` -> bool
- `saveAllTemplates` -> bool
- `saveAllTemplatesAndObjects` -> bool
- `saveAllUsedTemplates std::string` -> bool
- `saveFolderToArchive std::string bool bool` -> int
- `saveSpawners bool bool bool` -> void
- `saveTemplateToFile std::string std::string` -> bool
- `saveTemplateTreeStructure std::string std::string` -> int
- `saveVehicles bool` -> bool
- `setActiveLayer std::string` -> void
- `setActiveLayerId int` -> void
- `setActiveObject world::IObject_ptrproxy` -> world::IObject_ptrproxy
- `setActiveObjectTemplate world::IObjectTemplate_ptrproxy` -> world::IObjectTemplate_ptrproxy
- `ShowEntryPoints bool` -> bool
- `showLayer std::string` -> void
- `start world::IObject_ptrproxy` -> void
- `stop world::IObject_ptrproxy` -> void
- `updateAllTemplates` -> void
- `updateTemplate world::IObjectTemplate_ptrproxy` -> void

## Console (Console.*)

- `allowMultipleFileLoad bool` -> bool
- `bindKeyToConsoleScript int std::string` -> bool
- `echo bool` -> bool
- `echoErrors bool` -> bool
- `getActiveMethods std::string` -> std::string
- `getArgumentTypes std::string std::string` -> std::string
- `getCategory std::string std::string` -> std::string
- `getDelta std::string std::string` -> std::string
- `getEnumName std::string std::string int` -> std::string
- `getRange std::string std::string` -> std::string
- `getReturnType std::string std::string` -> std::string
- `getTypeDescription std::string std::string` -> std::string
- `hasBundledType std::string std::string` -> std::string
- `hasRange std::string std::string` -> std::string
- `isDynamic std::string std::string` -> std::string
- `isSetGet std::string std::string` -> std::string
- `listConstants std::string` -> std::string
- `listVariables std::string` -> std::string
- `maxCommandHistorySize int` -> int
- `maxHistorySize int` -> int
- `maxLineSize int` -> int
- `run std::string std::string std::string` -> std::string
- `useRelativePaths bool` -> bool
- `workingPath std::string` -> std::string

## Demo (demo.*)

- `recordDemo std::string` -> void

    Starts the Battlerecorder Recording. Needs to specify a name. File is saved in mods/(mod)/Demos. In My Documents/Project Reality/Profile/001 (i.e 002, 003, default) create a demos folder and place both files there.

- `restartDemo` -> void
- `shutdownDemo` -> void
- `stopRecording` -> void

    Console ~ Command

    Stops the Battlerecorder Recording. File is saved in mods/(mod)/Demos. In My Documents/Battlefield 2/Profile/001 etc create a demos folder and place both files there.

- `toggleCameraDemo` -> void
- `toggleDemoPauseOrPlay` -> void
- `togglePlayerDemo bool` -> void

## File Manager (fileManager.*)

- `addPath std::string` -> void
- `copyFile std::string std::string` -> bool
- `deleteFile std::string` -> bool
- `fileExists std::string` -> bool
- `mountArchive std::string std::string bool` -> void
- `moveFile std::string std::string` -> bool

## Swiff Host (swiffHost.*)

- `addAward int int int` -> void
- `addCredit std::string int` -> void
- `addGameMode std::string std::string` -> void
- `addRank int int int` -> void
- `enableScroller bool` -> void
- `loadImage std::string` -> bool
- `serverBrowserFrameSkips int` -> int
- `setScrollerRect int int int` -> void
- `setScrollFadeSpeed int` -> void
- `setScrollSpeed float` -> void

## Python Host (pythonHost.*)

- `reinitialize` -> bool
- `sendCommand std::string std::string std::string` -> bool

## Portal (portal.*)

- `debugLevel int` -> int
- `showStats bool` -> bool
