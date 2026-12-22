# Console: Animation System

## AnimationBundle (animationBundle.*)

- `abruptPlayback bool` -> bool
- `addAnimation std::string` -> void
- `addEvent std::string` -> void
- `fadeInTime float` -> float
    - Used in: AnimationSystem1p and 3p `.inc` files
    - Fade-in: Animation Start. Allows a smooth transition between animations.
    - The lower it is, the quicker it is.
    - A high value makes the transition slower and longer.
    - Fade in 0.01.
    - Example: Idle/Walking to Sprinting
- `fadeOutTime float` -> float
    - Used in: AnimationSystem1p and 3p `.inc` files
    - Fade out: Animation End.
    - Same as above, Fadeout `0.1`.
    - Fadeout `0.4` would make it take `0.4` seconds to finish an animation
    - Example: From Sprinting to Walk/Idle
- `getAnimationLength std::string` -> float
- `getAnimationStartTime std::string` -> float
- `getEventStartTime std::string` -> float
- `isLooping bool` -> bool
- `jumpToLastAnimationAtStop bool` -> bool
- `length float` -> float
- `listAnimations` -> std::string
- `listEvents` -> std::string
- `playBackward bool` -> bool
- `playForever bool` -> bool
- `removeAnimation std::string` -> void
- `removeEvent std::string` -> void
- `setAnimationLength std::string float` -> void
- `setAnimationStartTime std::string float` -> void
- `setEventStartTime std::string float` -> void
- `useSpeedAsTime bool` -> bool

## AnimationManager (animationManager.*)

- `fadeInTime float` -> float
- `ignoreMotherOrientation int` -> int
- `length float` -> float
    - Description: The length of the animation. Must match up with `ObjectTemplate.ammo.reloadTime` to sync.
    - Used in: "AnimationSystem1p, AnimationSystem3p.inc"
    - Lower value: Animation will be sped up.
    - Higher value: Animation will be slowed down.
- `looping bool` -> bool
    - Used in: "AnimationSystem1p, AnimationSystem3p.inc"
- `noiceAmplitude float` -> float
- `noiceFreq int` -> int
- `originalLength` -> float

## animationSystem.*

- `activestd::string` -> std::string
- `activeAnimation std::string` -> std::string
- `activeBundle std::string` -> std::string
- `activeTrigger std::string` -> std::string
- `activeValueHolder std::string` -> std::string
- `cameraSpring.amplitude Vec3` -> Vec3
- `cameraSpring.fire Vec3` -> Vec3
- `cameraSpring.hit Vec3` -> Vec3
- `cameraSpring.look Vec2` -> Vec2
- `cameraSpring.move Vec3` -> Vec3
- `cameraSpring.stiffness Vec3` -> Vec3
- `cameraSpring.use bool` -> bool
- `cameraSpring.zoomDamping Vec3` -> Vec3
- `create std::string` -> void
- `createAnimation std::string` -> anim.BoneAnimation\*
- `createBundle std::string` -> anim.Bundle\*
- `createTrigger std::string std::string` -> anim.Trigger\*
- `createValueHolder std::string` -> void
- `deleteActiveBundle` -> void
- `deleteActiveTrigger` -> void
- `hide` -> void
- `list` -> std::string
- `listAnimations` -> std::string
- `listBundles` -> std::string
- `listTriggers` -> std::string
- `listValueHolders` -> std::string
- `playbackModifier float` -> float
- `reloadScript` -> void
- `save std::string` -> void
- `saveActive` -> void
- `saveValueHolders` -> void

## AnimationSystem

- `AnimationSystem.listTriggerTypes` -> std::string

## animationTrigger (animationTrigger.*)

- `addBundle std::string` -> void
- `addChild std::string` -> void
- `clearValueHolder` -> void
- `fadeInTime float` -> float
- `getTypeName` -> std::string
- `idleTime Vec2` -> Vec2
- `listBundles` -> std::string
- `message int` -> int
- `removeBundle std::string` -> void
- `removeChild std::string` -> void
- `triggerOnAcceleration bool` -> bool
- `useDirection bool` -> bool
- `valueHolder std::string` -> std::string

## animationValueHolder (animationValueHolder.*)

- `getFilename` -> std::string
- `max float` -> float
- `min float` -> float
- `normal float` -> float
- `passOnMessage unsigned int` -> unsigned int
- `stopOnMessage unsigned int` -> unsigned int
- `values float float float` -> void
