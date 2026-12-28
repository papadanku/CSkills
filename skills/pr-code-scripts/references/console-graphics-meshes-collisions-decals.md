# Console Graphics: Collision, Mesh Renderer, Decals, and Textures

## collisionManager.*

- `buildDebugCollisionMeshes` -> void
- `create std::string` -> void
- `createTemplate std::string` -> void
    - Description: Creates a Collision Mesh template from the collision mesh name so it can be used in other files without creating a duplicate mesh
    - Used in: `.con` files for collision meshes
- `drawBoundingBoxes bool` -> void
- `drawForces bool` -> void
- `drawIntersectFaces bool` -> void
- `drawMeshes bool` -> void
- `drawNormals bool` -> void
- `drawOnlyRoot float` -> void
- `drawPivots bool` -> void
- `drawPrimitives bool` -> void
- `drawSoldierMesh bool` -> void
- `drawTestedFaces bool` -> void
- `getNameOfObjectInFocus` -> void
- `identityRotateObjectInFocus` -> void
- `rotateObjectInFocusAroundAxis uint float` -> void
- `rotateObjectInFocusAroundVector Vec3 float` -> void
- `setActiveLod int` -> void
- `setDrawDistance float` -> void
- `setGeometry bool` -> void
- `setSleepinessOfObjectInFocus int` -> void
    - `.con` presumably
    - Effect Unknown. Causes a game crash during loading when using `collisionManager.setSleepinessOfObjectInFocus 0` in a `.con` of a `GenericFirearm`
- `updateFlagsOfObjectInFocus U32 U32` -> void
- `useDeferredLoading bool` -> bool

## Collision

- `CollisionCheck.checkStaticCollisionMeshes int` -> void

## staticMeshRenderer.*

- `allowAnisoFiltering bool` -> bool
- `convertLightmapName std::string` -> std::string
- `enableLightIndexes bool` -> bool
- `enableLightMapAtlas bool` -> bool
- `enableNewLightmapNames bool` -> bool
- `enableRendering bool` -> bool
- `enableUnifiedIndexlist bool` -> bool
- `loadAllLightMapFiles std::string std::string` -> bool
- `loadAllLightMapFilesDLL std::string std::string` -> bool
- `materialCullingEnabled bool` -> bool
- `maxLightMappedLod int` -> int
- `noLods bool` -> bool

## Mesh Renderer

- `skinnedMeshRenderer.shaderQuality ShaderQuality` -> ShaderQuality

## Decal (decalManager.*)

- `decalGeomClipAngle float` -> float
- `decalNormalOffset float` -> float
- `drawStats bool` -> bool
- `fadeDistance float` -> float

    Set the View Distance of the Decals to start to fade. Works in level .con files

- `fadeOutAtPercentageOfTimeToLive float` -> float
- `generateTexture` -> bool
- `startFadePercentageOfFadeDistancel float` -> float
- `timeToLive float` -> float

    Time in seconds of how long will a vehicle, effect or projectile will last. For vehicles, if it has been exited for a time, it will blow up. Uses CRD Arguments.

    http://bfmods.com/mdt/scripting/ObjectTemplate/Properties/TimeToLive.html

## Texture Manager

- `texturemanager.customTextureSuffix std::string` -> std::string
