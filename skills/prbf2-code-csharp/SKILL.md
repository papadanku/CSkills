---
name: prbf2-code-csharp
description: Expert assistant for CS-Script (.csx) in Project Reality BF2 build scripts. Use when debugging, drafting, documenting, consulting, refactoring, or writing C# scripts for build automation, asset validation, map generation, and data processing in the Project Reality workspace.
---

# prbf2-code-csharp

Develop, debug, document, and refactor Project Reality BF2 CS-Script (`.csx`) build and automation scripts using repository patterns and Microsoft C# coding conventions.

## When to Use

- Debugging thread-safety issues, missing `#load` directives, path bugs, or null references in `.csx` scripts.
- Drafting new build automation, asset validation, or map generation scripts with `ScriptUI`, `ScriptProgress`, and `ScriptResult`.
- Refactoring existing `.csx` scripts or documenting contracts with XML doc comments and header block comments.

## Directory

- [The Microsoft C# style guide](references/microsoft-csharp-style-guide.md): Load before writing or reviewing C# formatting, layout, and language idioms.
- [The coding conventions guide](references/coding-conventions.md): Load for identifier naming rules and PR build repository conventions.
- [The code patterns and boilerplates guide](references/patterns.md): Load when drafting new `.csx` scripts or refactoring parallel loops and parsers.
- [The common utilities and API reference](references/api-reference.md): Load when calling `Reality.BF2`, `Reality.Utils`, `Common/*.csx`, or UI/progress helpers.

## Core Rules

- **No code golfing**: Write clear, step-by-step logic instead of dense one-liners, nested ternaries, or cryptic inline lambdas.
- **Indentation and layout**: Use 4 spaces per indentation level (no tabs), one statement and declaration per line, and Allman-style braces (`{` and `}` on their own lines) for every block -- including single-statement `if`, `for`, and `foreach` blocks.
- **Descriptive naming**: Use unambiguous variable and parameter names (for example, `soundFilePath`, `missingSoundCount`, `templateFilePaths`). Avoid single-letter names outside simple loop indices (`i`) and cryptic abbreviations.
- **Script metadata**: Include mandatory `#category`, `#name`, `#desc`, and `#load` directives in new `.csx` scripts.

## Architecture Defaults

- **Namespaces and utilities**: Prefer `Reality.BF2`, `Reality.BF2.Build`, `Reality.BF2.Console`, `Reality.Utils`, `Common/Files.csx`, and `ConFileParser.csx`.
- **Path resolution**: Always combine `Directories.CurrentModDirectory` or `Directories.CurrentModLevelsDirectory` with `Path.Combine`.
- **Parallelism**: Use `Build.GetParallelism()` with `ParallelOptions`; guard shared state with `Interlocked` operations or locks.
- **Result contracts**: Return a `ScriptResult` object with `Success`, `Header`, and `Message`.

## Validation

1. Confirm every referenced helper file has a matching `#load` directive.
2. Check parallel loops (`Parallel.ForEach`, `AsParallel()`) for unsynchronized writes to shared collections or counters.
3. Verify null handling when parsing `.con`, `.tweak`, and asset files.
4. Confirm 4-space indentation, Allman braces, and descriptive naming against [the Microsoft C# style guide](references/microsoft-csharp-style-guide.md) and [the coding conventions guide](references/coding-conventions.md).

## Gotchas

- Relative paths break when scripts run from different build working directories; resolve through `Directories.CurrentModDirectory` or `Directories.CurrentModLevelsDirectory`.
- Missing `#load` directives cause compile-time errors only inside the CS-Script runner, not always in standalone editor views.
