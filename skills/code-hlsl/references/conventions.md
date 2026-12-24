# HLSL Coding Conventions

General conventions for readable, maintainable HLSL shaders (`.hlsl`, `.hlsli`, `.fx`, `.fxh`) across Direct3D targets (`SM3.0` through `SM6.x`).

## Indentation & Formatting

- **4 spaces per indentation level**: Never use tabs.
- Place opening `{` and closing `}` on their own lines (Allman style) for functions, structs, and control-flow blocks.
- Keep one statement per line and align constant-buffer/struct fields cleanly.

## Include Guards

Use `#ifndef` / `#define` guards (or `#pragma once` when targeting DXC/FXC versions that support it) in every `.hlsli` / `.fxh` header:

```hlsl
#ifndef COMMON_LIGHTING_HLSLI
#define COMMON_LIGHTING_HLSLI

float3 ComputeFresnelSchlick(float cosTheta, float3 f0)
{
    float factor = saturate(1.0 - cosTheta);
    return f0 + (1.0 - f0) * pow(factor, 5.0);
}

#endif // COMMON_LIGHTING_HLSLI
```

## Naming & Semantics

- Use descriptive names with consistent prefixes for shader stage entry points (`VSMain`, `PSMain`, `CSMain`) and I/O structs (`VSInput`, `VSOutput`, `PSOutput`).
- Use `UPPER_SNAKE_CASE` for `#define` macros and preprocessor toggles.
- Use explicit semantics (`POSITION`, `NORMAL`, `TEXCOORD0`, `SV_Position`, `SV_Target0`, `SV_DispatchThreadID`) matching the target shader model (`SV_*` for SM4.0+).
- Do not rename engine-bound constant buffer fields, registers (`b#`, `t#`, `s#`, `u#`), or semantics unless updating the host CPU binding code together.

## Constant Buffer Packing (16-Byte Boundaries)

Pack fields in descending size order (`float4`, `float3` + `float`, `float2`, `float`) so no member straddles a 16-byte (`float4`) register boundary:

```hlsl
cbuffer FrameConstants : register(b0)
{
    float4x4 ViewProjection;
    float3 CameraPosition;
    float TimeSeconds;
    float2 ViewportInvSize;
    float NearPlane;
    float FarPlane;
};
```
