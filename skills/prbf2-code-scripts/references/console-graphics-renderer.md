# Console Graphics: Renderer (renderer.*)

- `allowA2M bool` -> bool
- `allowOnDemandPostProcessing bool` -> bool
- `ambientIlluminationRange Vec4` -> Vec4
- `ambientSun bool` -> bool
- `clearColor BaseVector3` -> BaseVector3
- `coronaFadeSpeed float` -> float
- `disableFadeOnRoads bool` -> bool
- `distanceCullConst float` -> float
- `distanceCullConstPCO float` -> float
- `divAccum float` -> float
- `draw1pMeshes bool` -> bool
- `draw1pZOnly bool` -> bool
- `drawBundledMeshes bool` -> bool
- `drawConsole bool` -> bool

    Turns off access to the in-game console if set to 0

- `drawDeferred bool` -> bool
- `drawFps int` -> int

    Displays the current frames per seconds and the time in milliseconds between frames

- `drawGraphs bool` -> bool
- `drawHud bool` -> bool

    Turns the heads up display (HUD) on or off

- `drawNametags bool` -> bool
- `drawObjects bool` -> bool
- `drawOvergrowth bool` -> bool
- `drawParticles bool` -> bool
- `drawPostProduction bool` -> bool
- `drawRoads bool` -> bool
- `drawSkinnedMeshes bool` -> bool
- `drawSkyDome bool` -> bool
- `drawStaticMeshes bool` -> bool
- `drawSunFlare bool` -> bool
- `drawTerrain bool` -> bool
- `drawTrees bool` -> bool
- `drawUndergrowth bool` -> bool
- `drawWatermark bool` -> bool
- `dumpScreen std::string` -> void
- `enableHWOcclusion bool` -> bool
- `fakeHDRBlendingFactor float` -> float
- `fakeHDRBlendingTimeDark double` -> double
- `fakeHDRBlendingTimeLight double` -> double
- `fakeHDREnabled bool` -> bool
- `fakeHDRHorizWeights std::string` -> std::string
- `fakeHDRPassGate float` -> float
- `fakeHDRVertWeights std::string` -> std::string
- `fakeHDRWeights std::string` -> std::string
- `fieldOfView1p float` -> float
- `fogColor Vec3` -> Vec3
- `fogStartEndAndBase Vec4` -> Vec4
- `forceBundledMeshLod int` -> int
- `forceSkinnedMeshLod int` -> int
- `forceStaticMeshMaxPolyPercentage int` -> int
- `forceStaticMeshSkipLod int` -> int
- `getQualityLodDistanceBM int` -> float
- `getQualityLodDistanceSKM int` -> float
- `getQualityLodDistanceSTM int` -> float
- `globalBundleMeshLodDistanceScale float` -> float
- `globalSkinnedMeshLodDistanceScale float` -> float
- `globalStaticMeshLodDistanceScale float` -> float
- `glowEnabled bool` -> bool
- `glowStrength float` -> float
- `isNightMap bool` -> bool
- `lightBlurStrength float` -> float
- `listScreenModes` -> void
- `makeTopWorldScreen U32 std::string Vec3` -> void
- `minCullDistance float` -> float
- `nightMode uint` -> uint
- `nightVisionEnabled bool` -> bool
- `nightVisionGradient std::string` -> std::string
- `nightVisionMaxPower float` -> float
- `nightVisionRegenRPS float` -> float
- `occlusionObjectsMaxFrames int` -> int
- `occlusionTerrainMaxFrames int` -> int
- `presentAsync bool` -> bool
- `presentSpinIfBusy bool` -> bool
- `qualityLodEnabled bool` -> bool
- `renderAheadLimit uint` -> uint
- `roadDepthBias float` -> float
- `roadLodDistMod float` -> float
- `roadSlopeScaleDepthBias float` -> float
- `screenDumpPath std::string` -> std::string
- `screenMode int` -> int
- `setQualityLodDistanceALL int float` -> void
- `setQualityLodDistanceBM int float` -> void
- `setQualityLodDistanceSKM int float` -> void
- `setQualityLodDistanceSTM int float` -> void
- `soldier.debugCharacterMode int` -> int
- `soldier.debugDrawCollision bool` -> bool
- `soldier.debugDrawSkeletons bool` -> bool
- `stopRenderMovie` -> void
- `tearGasStrength float` -> float
- `tvAmbient float` -> float
- `tvColor Vec3` -> Vec3
- `tvEnabled bool` -> bool
- `tvGranularity float` -> float
- `tvInterference float` -> float
- `tweakFarPlane1p float` -> float
- `tweakNearPlane float` -> float
- `tweakNearPlane1p float` -> float
- `vsync bool` -> bool
- `waterAnimSpeed float` -> float

    Sets the water speed.

- `waterColor Vec3` -> Vec3
- `waterFogColor Vec3` -> Vec3
- `waterFogStartEndAndBase Vec4` -> Vec4
- `watermarkFilename std::string` -> std::string
- `watermarkPos Vec2` -> Vec2
- `watermarkScale float` -> float
- `waterNormalMap std::string` -> std::string
- `waterScroll Vec2` -> Vec2
- `waterSpecularColor Vec4` -> Vec4
- `waterSpecularPower float` -> float
- `xpPerfFlags int` -> int
- `xpPerfFlags2 int` -> int
