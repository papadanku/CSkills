# Console Menu: Interface, HUD Items, and HUD Manager

## hudItems.*

- `setBool std::string bool` -> void
- `setFloat std::string float` -> void
- `setstd::string std::string std::string` -> void

## hudManager.*

- `addFavouriteServer bool` -> void
- `addTextureAtlas std::string` -> void
- `enableSayAllChatBox bool` -> void
- `enableSaySquadChatBox bool` -> void
- `enableSayTeamChatBox bool` -> void
- `refresh` -> bool
- `setCommMousePos int int` -> bool
- `setCommMouseSensitivity int` -> bool
- `setCommPos int int` -> bool
- `setCommSize int int` -> bool
- `setDisplayControlpoints bool` -> void
- `setDisplayTickets bool` -> void
- `setDone bool` -> void
- `setMapStatic bool` -> void
- `setMaximumNrOfCPs int` -> void
- `setMouseTextureArtillery std::string` -> bool
- `setMouseTextureCancel std::string` -> bool
- `setMouseTextureEmpty std::string` -> bool
- `setMouseTextureFull std::string` -> bool
- `setMouseTextureSupply std::string` -> bool
- `setMouseTextureUAV std::string` -> bool
- `setPaint bool` -> void
- `setPointerMouseSensitivity int` -> bool
- `setPointerSize int int` -> bool
- `setSpottedAngle float` -> void
- `setSpottedMenuPos int int` -> bool
- `setSpottedMenuSize int int` -> bool
- `setSpottedMousePos int int` -> bool
- `setTargetTop float` -> void
- `setUpdate bool` -> void

## Menu
## menuTeamManager (menuTeamManager.*)

- `addKit std::string` -> void
- `addTeam std::string std::string` -> void
- `addWeapon std::string int int` -> void
- `setTeamId int` -> void

## minimap (minimap.*)

- `setCommanderOffset Vec2` -> void
- `setCurrOrderList int` -> void
- `setDestinationBlend int` -> void
- `setFilterColor float float float` -> void
- `setFullScreenZoom int` -> void
- `setPaintAllKits` -> void
- `setPaintAllVehicles` -> void
- `setPaintKit int` -> void
- `setPaintVehicle int` -> void
- `setSourceBlend int` -> void
- `setZoom` -> void
- `toggleShowKits` -> void

## nametags (nametags.*)

- `createBar NametagItemIDs int int` -> void
- `createIcon NametagItemIDs` -> void
- `deathFadeOutTime float` -> float
- `deployableDistance double` -> double
- `enemyDotLimit float` -> float
- `enemyTagDelayTime double` -> double
- `enemyTagFadeInTime double` -> double
- `enemyTagFadeOutTime double` -> double
- `getCullDistance TagType` -> Vec2
- `manDownFadeOutTime float` -> float
- `maxCallDistance float` -> float
- `maxFriendlyDistance float` -> float
- `setCullDistance TagType Vec2` -> void
- `setTexture int std::string int` -> void
- `vehicleNametagOffset float` -> float
- `vehicleNametagOffsetFactor float` -> float
