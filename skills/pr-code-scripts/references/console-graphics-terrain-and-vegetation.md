# Console Graphics: Terrain, Heightmap, Overgrowth, and Undergrowth

## terrain.*

- `ambientColor Vec3` -> Vec3
- `create std::string` -> void
- `forceRenderStyle int` -> int
- `GIColor Vec3` -> Vec3
- `GIColorHigh Vec3` -> Vec3
- `GIColorLow Vec3` -> Vec3
- `init` -> void
- `load std::string` -> void
- `refreshTerrainSampling` -> void
- `sunColor Vec3` -> Vec3
- `terrainWaterColor Vec3` -> Vec3
- `waterAlphaAdd float` -> float
- `waterAlphaHeightMul float` -> float
- `waterAnimSpeed float` -> float
- `waterColor Vec3` -> Vec3
- `waterNormalMap std::string` -> std::string
- `waterQuality int` -> int
- `waterReflectivity float` -> float
- `waterScroll Vec2` -> Vec2
- `waterSpecularColor Vec4` -> Vec4
- `waterSpecularPower float` -> float
- `waterSunIntensity float` -> float
- `waterTransparency float` -> float

## terrainCuller.*

- `baseCellSize int` -> int
- `checkInside bool` -> bool
- `cullerType int` -> int
- `detailCullMaxLevel int` -> int
- `lod0SwitchStart float` -> float
- `lod0SwitchStop float` -> float
- `lod1SwitchStart float` -> float
- `lod1SwitchStop float` -> float
- `lod2Start float` -> float
- `lodSwitchDistance int` -> int
- `updateLodLevel bool` -> bool
- `useStitchedLods bool` -> bool

## heightmapcluster.*

- `addHeightmap std::string int int` -> void
- `compileWaterMeshesIntoHeightmap` -> void
- `create std::string` -> void
- `importSurroundingRawHeightMap std::string` -> bool
- `intersectCameraRay` -> void
- `setClusterSize int` -> void
- `setHeightmapSize int` -> void
- `setSeaWaterLevel float` -> void
- `smoothEdges int float float` -> void
- `stitchEdges` -> void

## heightmap.*

- `loadHeightData std::string` -> void
- `loadMaterialData std::string` -> void
- `setBitResolution int` -> void
- `setMaterialScale int` -> void
- `setModified bool` -> void
- `setScale Vec3` -> void
- `setSize int int` -> void

## overgrowth.*

- `addMaterial std::string uint` -> bool
- `addType std::string` -> bool
- `closeDistFade float` -> float
- `closeDistPercentage float` -> float
- `editorEnable float` -> float
- `exportToTerrainTexture` -> void
- `generateAll` -> void
- `generateAtlas` -> void
- `getActiveMaterialName` -> std::string
- `getGeometryList` -> std::string
- `getLodDistance` -> float
- `getMaterialList` -> std::string
- `getTypeList` -> std::string
- `lodTimer float` -> float
- `paintMaterial float float float` -> void
- `paintShadowmap float float float` -> void
- `path std::string` -> std::string
- `postLoad` -> void
- `preLoad` -> void
- `removeActiveMaterial` -> bool
- `removeActiveType` -> bool
- `save` -> void
- `setActiveMaterial std::string` -> void
- `setActiveType std::string` -> void
- `viewDistance float` -> float
- `viewDistanceScale float` -> float

## overgrowthType.*

- `density float` -> float
- `geometry std::string` -> std::string
- `minRadiusToOthers float` -> float
- `minRadiusToSame float` -> float
- `normalScale float` -> float
- `randomScale Vec2` -> Vec2
- `rotationScale float` -> float

## Undergrowth (undergrowth.*)

- `dynamicShadowsEnable bool` -> bool
- `enabled bool` -> bool
- `load std::string` -> void
- `reload` -> void
- `simpleShaderEnable bool` -> bool
- `test uint` -> uint
- `test2 float` -> float
- `viewDistanceFade float` -> float
- `viewDistanceScale float` -> float
- `zPassPatchCount uint` -> uint
