# Console Graphics: Lighting, Shadows, Shaders, and Environment Maps

## Light Manager (lightManager.*)

- `ambientColor Vec3` -> Vec3
- `defaultEffectLightAffectionFactor float` -> float
- `dynamicPointColor Vec3` -> Vec3
- `dynamicPointColorHigh Vec3` -> Vec3
- `dynamicPointColorLow Vec3` -> Vec3
- `dynamicPointScale float` -> float
- `effectShadowColor Vec3` -> Vec3
- `effectSunColor Vec3` -> Vec3
- `enableStencilCullerReset bool` -> bool
- `enableSun bool` -> bool
- `groundHemi std::string` -> std::string
- `hemiLerpBias float` -> float
- `init` -> void
- `lightCullDistance float` -> float
    - Used in `sky.con`
    - Raises the default limit of the culling of lightsources from a distance.
    - Example: `lightManager.lightCullDistance 2000` which extends the rendering of the lightsource.
- `lightMapAmbientAlphaCutoffRange Vec2` -> Vec2
- `maxLightsPerBundledMesh int` -> int
- `maxLightsPerSkinnedMesh int` -> int
- `maxLightsPerStaticMesh int` -> int
- `maxLightsPerTerrainPatch int` -> int
- `maxLodForMaterialBatching int` -> int
- `singlePointColor Vec3` -> Vec3
- `singlePointColorHigh Vec3` -> Vec3
- `singlePointColorLow Vec3` -> Vec3
- `skinnedMeshShaderLodDistance float` -> float
- `skyColor Vec3` -> Vec3
- `skyColorHigh Vec3` -> Vec3
- `skyColorLow Vec3` -> Vec3
- `staticLightBlendingTime double` -> double
- `staticSkyColor Vec3` -> Vec3
- `staticSkyColorHigh Vec3` -> Vec3
- `staticSkyColorLow Vec3` -> Vec3
- `staticSpecularColor Vec3` -> Vec3
- `staticSunColor Vec3` -> Vec3
- `sunColor Vec3` -> Vec3
- `sunColorHigh Vec3` -> Vec3
- `sunColorLow Vec3` -> Vec3
- `sunDirection Vec3` -> Vec3
- `sunSpecColor Vec3` -> Vec3
- `sunSpecColorHigh Vec3` -> Vec3
- `sunSpecColorLow Vec3` -> Vec3
- `treeAmbientColor Vec3` -> Vec3
- `treeSkyColor Vec3` -> Vec3
- `treeSunColor Vec3` -> Vec3

## Shadow Manager (shadowManager.*)

- `allowAlphaShadows bool` -> bool
- `alphaShadowThreshold float` -> float
- `dropShadowClipHeightOffset float` -> float
- `dynamic1pShadowsEnabled bool` -> bool
- `dynamicShadowsEnabled bool` -> bool
- `dynamicStaticMeshShadowsEnabled bool` -> bool
- `lightmapIntensityBias float` -> float
- `occludedSkyNightIntensity float` -> float
- `shadow80Line float` -> float
- `shadowFromBundledMeshLod int` -> int
- `shadowFromSkinnedMeshLod int` -> int
- `shadowFromStaticMeshLod int` -> int
- `shadowFromTerrainLod int` -> int
- `shadowIntensityBias float` -> float
- `shadowMapBitDepth int` -> int
- `shadowMapDepthBias float` -> float
- `shadowMapDepthDistance float` -> float
- `shadowMapIncludeStaticMeshes bool` -> bool
- `shadowMapObjectSize int` -> int
- `shadowMapSize int` -> int
- `shadowMapSlopeBias float` -> float
- `shadowMergeDynamicShadowFrustums bool` -> bool
- `shadowOccluderOversizeFactor float` -> float
- `shadowOverrideQuality int` -> int
- `shadowPSMFovY float` -> float
- `shadowPSMUseSlideback bool` -> bool
- `shadowPSMUseUnitCubeClipping bool` -> bool
- `shadowPSMZFarOffset float` -> float
- `shadowPSMZMinInfinityZ float` -> float
- `shadowPSMZNearOffset float` -> float
- `shadowShowFrustums bool` -> bool
- `shadowSunExtrusionLength float` -> float
- `shadowSunHeightOverFade Vec2` -> Vec2
- `shadowSunScalePower float` -> float
- `shadowTestBelowRayLenght float` -> float
- `shadowTSMFocus float` -> float
- `shadowUpdateFactor float` -> float
- `shadowUpdatesEnabled bool` -> bool
- `shadowUseSweepTest bool` -> bool
- `useLSSMOptimizations bool` -> bool
- `usePSMOptimizations bool` -> bool

## Shader Manager (shadermanager.*)

- `byPassDiceStates bool` -> bool
- `compileDebugTerrain bool` -> bool
- `compilePartialPrecisionTypes bool` -> bool
- `compileSkipOptimizations bool` -> bool
- `compileUsePartialPrecision bool` -> bool
- `compileUsePreShaders bool` -> bool
- `compileUsePS2A bool` -> bool
- `compileWithDebug bool` -> bool
- `listEffects` -> void
- `reloadAllEffects` -> void
- `reloadEffect std::string` -> void

## Envmap Manager (envmapManager.*)

- `generateEnvMaps` -> void
- `loadEMIFile std::string` -> void
- `perPixelEnvironmentMappingEnabled bool` -> bool
- `save` -> void

## Hemimap (hemiMapManager.*)

- `hemiLerpBias float` -> float
- `makeHemiMap unsigned long std::string Vec3` -> bool
- `setBaseHemiMap std::string Vec3 float` -> bool
