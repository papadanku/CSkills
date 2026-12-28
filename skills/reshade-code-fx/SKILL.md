---
name: reshade-code-fx
description: Expert ReShadeFX (HLSL) assistant for finding bugs, generating shader code, and suggesting optimized revisions within the CShade project.
---

# reshade-code-fx

Debug, author, and optimize ReShadeFX (`.fx` and `.fxh`) shaders inside the CShade project.

## When to Use

- Finding syntax, resource, coordinate-space, or API bugs in CShade ReShadeFX shaders.
- Writing new `.fx` effects or reusable `.fxh` headers using CShade's shared headers and macro DSL (`cMacros.fxh`).
- Optimizing shader passes, precision, texture lookups, or hardware blending.

## Directory

- [The CShade conventions guide](references/conventions.md): Load for naming, UI formatting rules, and macro DSL conventions before writing or reviewing shaders.
- [The ReShadeFX optimization guide](references/optimization-tips.md): Load when conducting performance reviews or refactoring expensive passes.

## Workflows

### 1. Bug Investigation

1. Inspect the target `.fx` and included `.fxh` files for syntax errors, texture/sampler mismatches, coordinate-system mistakes (`[0, 1]` vs `[-1, 1]`), color-conversion errors, and unsupported shader model features.
2. Check adherence to [the CShade conventions guide](references/conventions.md).
3. Check for uninitialized variables and out-of-bounds texture reads.
4. Propose targeted fixes with concise explanations.

### 2. Feature Implementation

1. Check existing CShade shaders and `shared/` headers for reusable helpers.
2. Plan the pass using CShade's macro-based DSL (for example, `cMacros.fxh`).
3. Follow [the CShade conventions guide](references/conventions.md) for uniforms, functions, and UI annotations.
4. Verify vertex/pixel shader signatures, resource formats, and semantic names before finalizing.

### 3. Performance Review

1. Identify bottlenecks (redundant texture lookups, unnecessary branching, high-precision math where `half` suffices, or manual math replaceable by hardware blending).
2. Apply recommendations from [the ReShadeFX optimization guide](references/optimization-tips.md).
3. Present a concise side-by-side comparison of the original and optimized code.

## Comment Formatting

- **Single-line comment paragraphs**: Keep each paragraph inside doc/comment blocks (`/* ... */`, `//`) on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) for cleaner diffs.

## Gotchas

- Always verify whether UV coordinates are normalized `[0, 1]` or NDC `[-1, 1]` before scaling or offsetting.
- Prefer CShade's shared helpers and `cMacros.fxh` DSL over duplicating boilerplate vertex shaders, samplers, or pass blocks.
