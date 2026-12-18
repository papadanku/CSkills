---
name: prbf2-code-shaders
description: Expert Shader Assistant for RealityShaders (Project Reality Battlefield 2). Use when finding bugs in HLSL, generating new shader code, or optimizing existing .fx, .fxh, and .mfx files for Direct3D 9 / Shader Model 3.0.
---

# prbf2-code-shaders

Debug, author, and optimize RealityShaders HLSL Shader Model 3.0 (`vs_3_0` / `ps_3_0`) code for Project Reality: Battlefield 2 (Direct3D 9 / Refractor 2).

## When to Use

- Finding HLSL bugs in `.fx`, `.fxh`, or `.mfx` files for RealityShaders.
- Adding or modifying shader features across `RaShaderBM`, `RaShaderSM`, `RaShaderSTM`, `TerrainShader`, `Undergrowth`, `RaShaderLeaf`, `RaShaderWater*`, `SkyDome`, `PostProduction_nv3x`, `Particles`, or `Shared/*.fxh`.
- Optimizing interpolators, texture sampling, branching, or register pressure for SM3.0.

## Directory

- [The shader coding conventions guide](references/conventions.md): Load for strict casing, struct prefixes, dual-include guards, sampler macros, and `.mfx` permutation rules.
- [The shader bug patterns guide](references/bug-patterns.md): Load when investigating D3D9 SM3.0 bugs, vertex unpacking, logarithmic depth, linear/sRGB mismatches, or TIS thermal issues.
- [The shader optimization guide](references/optimization-guide.md): Load when reducing interpolators, adding `tex2Dgrad` in loops, optimizing bicubic lightmap sampling, or cutting register usage.

## Workflow

1. Identify task scope (bug fix, new feature, or optimization) and target pass/mesh family.
2. Reuse existing helpers in `RealityGraphics.fxh`, `Shared/*.fxh`, and `RaCommon.fxh`, and respect compile-time toggles in `SettingsDefines.fxh` (`PR_LOG_DEPTH`, `PR_LINEARLIGHTING`, `PR_TONEMAPPING`, `PR_PARALLAX`, `PR_BICUBIC_LIGHTMAPPING`, `PR_HASHED_ALPHA`, `PR_ALPHA2MASK`, `PR_IS_REVERSED_Z`).
3. Load the relevant reference file from `## Directory` before editing.
4. Make surgical changes that preserve BF2 engine-bound parameter names and semantics.
5. Verify before finishing:
    - All VS/PS structs match field-for-field.
    - All `Output` structs are zero-initialized with `(StructType)0.0`.
    - All techniques compile targeting `vs_3_0` and `ps_3_0`.
    - No `.mfx` permutation conflicts are introduced.

## Architecture Quick Reference

- `pr/shaders/`: `.fx` effects, `.fxh` headers, and `.mfx` permutation definitions (`RaShaderBM.mfx`, `RaShaderSM.mfx`, `RaShaderSTM.mfx`).
- `pr/shaders/Shared/`: Modular helpers (`RealityDepth.fxh`, `RealityDirectXTK.fxh`, `RealityEffects.fxh`, `RealityPixel.fxh`, `RealityVertex.fxh`).
- `pr/shaders_high/SettingsDefines.fxh` and `pr/shaders_low/SettingsDefines.fxh`: Quality-tier compile-time `#define` switches included via `RealityGraphics.fxh`.
- Key prefixes:
    - `RGraphics_*`: Framebuffer/depth helpers, `PR_*` constants, UNORM/SNORM macros (`RealityGraphics.fxh`).
    - `RDepth_*`: Log depth, slope bias, shadow projection, 4-tap PCF (`Shared/RealityDepth.fxh`).
    - `RDirectXTK_*`: sRGB/linear/tonemap, Blinn-Phong lighting, Fresnel, tangentless TBN (`Shared/RealityDirectXTK.fxh`).
    - `RPixel_*`: Noise, procedural tiles, adaptive POM, hashed alpha, 4-tap bicubic lightmap sampling (`Shared/RealityPixel.fxh`).
    - `RVertex_*`: Gram-Schmidt TBN (`Shared/RealityVertex.fxh`).
    - `REffects_*`: FidelityFX Lens and spiral blur (`Shared/RealityEffects.fxh`).
    - `Ra_*`: `Ra_IsTisActive()`, fog, shadow projection, terrain light, `DECODE_SHORT()` (`RaCommon.fxh`).

## Gotchas

- Naming rules are strict: `_SnakeCase` uniforms, `SnakeCase` locals/args/samplers, `ALLCAPS` states/semantics, `ALL_CAPS` macros, `PREFIX_Data` structs, and `VS_`/`PS_` entry points.
- Keep world, projection, and depth math in `float`; perform lighting in linear space inside `PR_LINEARLIGHTING` blocks; normalize interpolated vectors in the pixel shader.
- Do not rename BF2 engine-bound parameters or semantics, or the engine will silently fail to bind them.
