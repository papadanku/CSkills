---
name: pr-code-hlsl
description: HLSL shader assistant for Direct3D (SM3.0–SM6.x) and Project Reality BF2 RealityShaders (.fx/.fxh/.mfx, D3D9/SM3.0). Use when debugging, authoring, or optimizing vertex, pixel, or compute shaders.
---

# HLSL Expert Assistant (`pr-code-hlsl`)

Debug, author, refactor, and optimize HLSL shaders (`.hlsl`, `.hlsli`, `.fx`, `.fxh`) across Direct3D targets (`vs_*`, `ps_*`, `cs_*`) with **4-space indentation**, explicit precision, and clean constant-buffer layouts.

## When to Use

- Finding HLSL bugs in vertex, pixel, geometry, or compute shaders.
- Drafting new lighting, post-processing, depth/shadow, sampling, or compute shader code.
- Reducing interpolators, texture samples, divergence, or VGPR/register pressure.

## Directory

All reference guides live one level deep in `references/`:

- [The HLSL coding conventions guide](./references/conventions.md): Load for 4-space formatting, naming, include guards, constant-buffer packing, and shader signature conventions.
- [The HLSL bug patterns guide](./references/bug-patterns.md): Load when investigating NaN/Inf artifacts, gradient/mipmap errors, linear vs. sRGB mismatches, depth precision, or matrix multiplication issues.
- [The HLSL optimization guide](./references/optimization-guide.md): Load when cutting interpolators, ALU instructions, texture fetches, dynamic branching, or register pressure.

## Workflow

1. Identify target shader stage (`vs`, `ps`, `cs`), shader model (for example, SM5.0 vs. SM6.0+), and API constraints (DX11/FXC vs. DX12/DXC).
2. Load the relevant reference file(s) from `## Directory` before editing.
3. Preserve engine-bound constant buffer layouts, resource registers (`t#`, `s#`, `b#`, `u#`), and semantics.
4. Make surgical changes with explicit precision, safe math guards, and matching VS/PS struct signatures.
5. Verify before finishing:
    - All output structs are zero-initialized with `(StructType)0`.
    - All stage input/output structs and semantics match exactly.
    - No implicit truncation, unguarded `pow`/`rsqrt`/`normalize`, or divergent gradient ops remain.
    - Constant buffer packing respects 16-byte register boundaries.

## Code Style & Readability Rules

- **Indentation & layout**: Use **4 spaces per indentation level** (no tabs), one statement per line, and clear horizontal spacing around operators.
- **Precision & math**: Keep world positions, projection matrices, and depth math in `float` (32-bit); use `min16float`/`half` only where precision and range are verified safe. Perform lighting in linear color space, not sRGB.
- **Matrix order**: Be explicit about row-major vs. column-major conventions and match `mul(vector, matrix)` vs. `mul(matrix, vector)` consistently across the codebase.
- **Initialization**: Zero-initialize output structs before assigning fields (`PSOutput output = (PSOutput)0;`).
- **Single-line comment paragraphs**: Keep each paragraph inside doc/comment blocks (`/* ... */`, `//`) on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) for cleaner diffs.

## Gotchas

- Calling `Sample()`, `ddx()`, or `ddy()` inside non-uniform dynamic branches or variable-length loops causes undefined derivatives or compiler failures; use `SampleGrad()` or `SampleLevel()` instead.
- Constant buffer members cannot straddle 16-byte (`float4`) boundaries — a misaligned `float3` + `float2` silently shifts layout compared to the CPU struct.
- Negative bases in `pow(x, y)` or zero-length vectors in `normalize(v)` produce `NaN` that spreads across bloom, temporal AA, and post-processing passes; guard with `max(x, 0.0)` and `max(dot(v, v), 1e-6)`.

## Project Reality: BF2 (RealityShaders / D3D9 SM3.0)

When editing `.fx`, `.fxh`, or `.mfx` files in RealityShaders (`vs_3_0` / `ps_3_0`, Refractor 2), reuse `RealityGraphics.fxh`, `Shared/*.fxh`, and `RaCommon.fxh`, respect `SettingsDefines.fxh` toggles (`PR_LOG_DEPTH`, `PR_LINEARLIGHTING`, `PR_TONEMAPPING`, `PR_PARALLAX`, `PR_BICUBIC_LIGHTMAPPING`, `PR_HASHED_ALPHA`, `PR_ALPHA2MASK`, `PR_IS_REVERSED_Z`), and load:

- [PR:BF2 shader conventions](./references/pr-conventions.md): Casing, struct prefixes, dual-include guards, sampler macros, and `.mfx` permutation rules.
- [PR:BF2 shader bug patterns](./references/pr-bug-patterns.md): D3D9 SM3.0 bugs, vertex unpacking, log depth, linear/sRGB, and TIS thermal issues.
- [PR:BF2 shader optimization guide](./references/pr-optimization-guide.md): Interpolators, `tex2Dgrad` in loops, bicubic lightmaps, and register pressure.
