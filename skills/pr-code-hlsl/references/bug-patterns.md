# HLSL Bug Patterns

Common HLSL shader bugs, precision traps, and compile/runtime failure modes.

## Uninitialized Output Structs

Partially assigned output structs leave garbage values or trigger FXC/DXC warnings (`X4000`). Always zero-initialize at the start of the entry point:

```hlsl
PSOutput PSMain(VSOutput input)
{
    PSOutput output = (PSOutput)0;
    output.Color = float4(1.0, 1.0, 1.0, 1.0);
    return output;
}
```

## NaN / Inf Propagation

Negative bases in `pow(x, y)`, zero-length vectors in `normalize(v)`, or division by zero produce `NaN` that spreads across bloom, SSAO, and TAA passes:

- Guard `pow(max(x, 0.0), y)` (or use `max(x, 1e-6)` when `y <= 0`).
- Guard `normalize` when vector length may be zero: `float lenSq = dot(v, v); float3 n = (lenSq > 1e-8) ? v * rsqrt(lenSq) : float3(0.0, 0.0, 1.0);`.
- Avoid unguarded reciprocals `1.0 / denominator` on dynamic inputs.

## Derivatives & Sampling Inside Branches/Loops

Calling `Sample()`, `tex2D()`, `ddx()`, or `ddy()` inside non-uniform branches or variable-length loops causes undefined derivatives or compiler errors (`X3570` / `X3595`).

- Precompute `float2 dx = ddx(uv); float2 dy = ddy(uv);` before the branch/loop and call `SampleGrad(samplerState, uv, dx, dy)` (or `tex2Dgrad`), or use `SampleLevel(samplerState, uv, mipLevel)` when gradients are unnecessary.

## Linear vs. sRGB Mismatches

- Perform lighting, blending, filtering, and tonemapping in **linear** color space.
- Decode sRGB textures via hardware `_SRGB` formats or explicit conversion, and encode to sRGB only at final output (or via an sRGB render target).

## Matrix Multiplication Order & Depth Precision

- Confirm whether matrices uploaded from the CPU are row-major or column-major and keep `mul(pos, mat)` vs. `mul(mat, pos)` consistent across all shaders.
- Keep world positions, view/projection matrices, and depth reconstruction in 32-bit `float` (never `half` / `min16float`).
- Account for reversed-Z (`Near = 1.0`, `Far = 0.0`) or logarithmic depth conventions before assuming depth ordering.

## Normal Interpolation

Vectors interpolated between vertex and pixel shaders shorten across triangles. Always re-normalize `normal`, `tangent`, and `viewDir` inside the pixel shader before lighting calculations.
