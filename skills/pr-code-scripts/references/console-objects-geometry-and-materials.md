# Console Objects: Geometry Templates and Materials

## geometryTemplate.*

- `active IGeometryTemplate*` -> IGeometryTemplate\*
- `color Vec3` -> Vec3
- `compressVertexData bool` -> bool
- `depth float` -> float
- `doNotGenerateLightmaps bool` -> bool
- `dumpInstances` -> void
- `glowFadeOutDistEnd float` -> float
- `glowFadeOutDistStart float` -> float
- `glowing bool` -> bool
- `height float` -> float
- `ignoreLeafLighting bool` -> bool
- `innerRadius float` -> float
- `lenght float` -> float
- `length float` -> float
- `lightmapOverride bool` -> bool
- `maxSkip3pLods uint` -> uint
- `maxSkipWreckLods uint` -> uint
- `maxTextureRepeat int` -> int
- `meshDetailLevel int` -> int
- `name` -> std::string
- `noLighting bool` -> bool
- `nrOfAnimatedUVMatrix int` -> int
- `outerRadius float` -> float
- `radius1 float` -> float
- `radius2 float` -> float
- `rings uint` -> uint
- `setLightmapSizeAll int int int` -> void
- `setMaterialParallaxHeightScale int int int` -> void
- `setMaterialReflectionScale int int int` -> void
- `setSpecularStaticGloss int int int` -> void
- `setSubGeometryLodDistance int int float` -> void
- `shader std::string` -> std::string
- `shadowDetailLevel int` -> int
- `sides uint` -> uint
- `slices uint` -> uint
- `stacks uint` -> uint
- `tesselation BaseVector2` -> BaseVector2
- `texture std::string` -> std::string
- `useRadiusForShadowDepth bool` -> bool
- `useRadiusForShadowSpatial bool` -> bool
- `width float` -> float

## GeometryTemplate.*

- `create std::string std::string` -> IGeometryTemplate\*
    - Used in `.con` files
    - Creates a Geometry Mesh template from the geometry mesh name so it can be used in other files without creating a duplicate mesh
- `printInfo bool` -> std::string

## material.*

- `active unsigned int` -> unsigned int
- `damageLoss float` -> float
- `elasticity float` -> float
- `friction float` -> float
- `hasWaterPhysics bool` -> bool
- `isBarbwire bool` -> bool
- `isOneSided bool` -> bool
- `isSeeThrough bool` -> bool
- `maxDamageLoss float` -> float
- `minDamageLoss float` -> float
- `name std::string` -> std::string
- `overrideNeverPenetrate bool` -> bool
- `penetrationDeviation float` -> float
- `projectileCollisionHardness float` -> float
- `resistance float` -> float
- `type int` -> int

## materialManager.*

- `attMaterial unsigned int` -> void
- `createCell unsigned int unsigned int` -> void
- `damageMod float` -> float
- `defMaterial unsigned int` -> void
- `setDecalTemplate unsigned int IObjectTemplate_ptrproxy` -> void
- `setEffectTemplate unsigned int IObjectTemplate_ptrproxy` -> void
- `setSoundTemplate unsigned int IObjectTemplate_ptrproxy` -> void

