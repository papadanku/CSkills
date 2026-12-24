# HLSL Optimization Guide

Practical GPU optimization patterns for reducing bandwidth, ALU cost, divergence, and register pressure.

## Interpolators & Vertex-to-Pixel Packing

- Minimize the number of `TEXCOORD#` interpolators exported from the vertex shader; pack related pairs into `float4` (`float2 uv0` + `float2 uv1`).
- Move view- or vertex-constant work (such as light directions, fog factors, or tangent basis construction) to the vertex shader when linear interpolation is visually sufficient.

## Texture Sampling & Bandwidth

- Reuse already-sampled texels instead of sampling the same texture multiple times for separate channels.
- Use `SampleLevel()` when mip level is known or constant (for example, in compute shaders or full-screen passes).
- Use `GatherRed()` / `Gather()` (SM5.0+) for multi-tap PCF shadows, bilinear taps, or depth min/max reductions instead of four separate `Sample()` calls.

## ALU & Register Pressure

- Replace `pow(x, 2.0)` / `pow(x, 4.0)` with explicit multiplies (`x2 = x * x; x4 = x2 * x2;`).
- Prefer `rcp(x)`, `rsqrt(x)`, and `mad(a, b, c)`-friendly expressions; avoid redundant `normalize()` calls on already-normalized unit vectors.
- Keep live temporary variables in tight scopes so the compiler can recycle registers and improve occupancy.
- Use `min16float` / `half` (SM6.2 native 16-bit types where supported) only after verifying range and precision do not introduce banding or overflow.

## Branching & Divergence

- Prefer branchless `lerp`, `step`, `saturate`, and `clamp` for cheap, short arithmetic choices.
- Use `[branch]` only when an entire warp/wavefront is likely to skip expensive work (such as texture fetches or shadow loops); otherwise let the compiler flatten or predicate.
- Use `[unroll]` sparingly on small fixed-count loops; unrolling large loops increases instruction cache and register pressure.
