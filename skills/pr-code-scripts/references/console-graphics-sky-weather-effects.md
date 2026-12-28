# Console Graphics: Skydome, Weather, Particles, and Effects

## Skydome (skyDome.*)

- `cloudLerpFactors Vec2` -> Vec2
- `cloudTemplate std::string` -> std::string
- `cloudTexture std::string` -> std::string
- `cloudTexture2 std::string` -> std::string
- `domePosition Vec3` -> Vec3
- `domeRotation float` -> float
- `domeSize float` -> float
- `fadeCloudsDistances Vec2` -> Vec2
- `flareDirection Vec3` -> Vec3
- `flareFadeAdd float` -> float
- `flareFadeMul float` -> float
- `flareTemplate std::string` -> std::string
- `flareTexture std::string` -> std::string
    - Map: `Sky.con`
    - The texture of the sunflare/actual sunflare.
    - When switching to a map with no sunflare, it will still use the previous maps one.
    - So for maps like Fallujah West/Saaremaa, an invisible texture needs to be defined instead to prevent the sunflare bug.
    - Usage: `Skydome.flareTexture common\textures\sunflare\Sunglow_no`
- `hasCloudLayer bool` -> bool
- `hasCloudLayer2 bool` -> bool
- `lightingBlend float` -> float
- `lightingColor Vec3` -> Vec3
- `scrollDirection Vec2` -> Vec2
- `scrollDirection2 Vec2` -> Vec2
- `skyTemplate std::string` -> std::string
- `skyTexture std::string` -> std::string

## weatherManager.*

- `doubleStrikeMaxDelay float` -> float
- `doubleStrikeMinDelay float` -> float
- `doubleStrikeProbability float` -> float
- `inFadeSegments float` -> float
- `lightningBlendOutTime float` -> float
- `lightningColor Vec4` -> Vec4
- `lightningDuration float` -> float
- `lightningGroundPenetration float` -> float
- `lightningMaxInterval float` -> float
- `lightningMaxPos Vec3` -> Vec3
- `lightningMinInterval float` -> float
- `lightningMinPos Vec3` -> Vec3
- `lightningPertubation float` -> float
- `lightningScale Vec2` -> Vec2
- `lightningSegments int` -> int
- `lightningSFXDelay float` -> float
- `lightningSFXName std::string` -> std::string
- `outFadeSegments float` -> float
- `skyBlendOutTime float` -> float
- `stormEnabled bool` -> bool

## windManager.*

- `globalWindDirection Vec3` -> Vec3
- `globalWindSpeed float` -> float

## Particles.*

- `enableOldParticles bool` -> bool
- `enableParticles bool` -> bool

## particleSystemManager.*

- `affectedByWind bool` -> bool
- `drawBoundingBoxEnable bool` -> bool
- `drawStats bool` -> bool
- `generateTexture` -> bool
- `overdrawScale float` -> float
- `particleSystemShaderQuality uint` -> uint
- `qualityLevel int` -> int
- `resetStats` -> void
- `startFadePercentageOfViewDistance float` -> float
- `startLodPercentageOfLodDistance float` -> float
- `viewDistance float` -> float

## Effect Tweak (effectTweak.*)

- `setAgeScaleFactorForAllEffects float` -> void
- `setAlphaIntensityForAllEffects float` -> void
- `setEmitScaleFactorForAllEffects float` -> void
- `setEmitSpeedScaleFactorForAllEffects float` -> void
- `setSoundIntensity float` -> void
- `setStartAgeForAllEffects float` -> void
