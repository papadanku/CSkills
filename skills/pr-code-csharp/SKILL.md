---
name: pr-code-csharp
description: C# assistant (Microsoft conventions, 4-space indent, Allman braces) for general .NET apps/tools and Project Reality BF2 CS-Script (.csx) build scripts. Use when writing, debugging, or refactoring C# or .csx code.
---

# C# Expert Assistant (`pr-code-csharp`)

Debug, author, document, and refactor C# code using modern .NET idioms, Microsoft C# coding conventions, **4-space indentation**, and Allman-style braces.

## When to Use

- Writing, refactoring, or reviewing C# classes, services, CLI tools, libraries, or scripts.
- Debugging nullability issues, async/await deadlocks, race conditions, resource leaks, or LINQ bugs.
- Documenting public APIs with XML documentation comments (`/// <summary>...</summary>`).

## Directory

All reference guides live one level deep in `references/`:

- [The Microsoft C# style guide](./references/microsoft-csharp-style-guide.md): Load before writing or reviewing C# naming, formatting, layout, and language idioms.
- [The coding conventions guide](./references/coding-conventions.md): Load for identifier naming rules, async/nullability conventions, and comment discipline.
- [The code patterns guide](./references/patterns.md): Load when drafting file I/O, parallel loops, `IDisposable` handling, error handling, or structured result types.

## Core Rules

- **No code golfing**: Write clear, step-by-step logic instead of dense one-liners, nested ternaries, or cryptic inline lambdas.
- **Indentation and layout**: Use **4 spaces per indentation level** (no tabs), one statement and one declaration per line, and Allman-style braces (`{` and `}` on their own lines) for every block — including single-statement `if`, `for`, `foreach`, and `while` blocks.
- **Descriptive naming**: Use unambiguous names (`inputFilePath`, `missingItemCount`, `recordEntries`). Avoid single-letter names outside simple loop indices (`i`, `j`) or standard generic type parameters (`T`).
- **Keywords over BCL names**: Use C# keywords (`string`, `int`, `bool`, `object`) rather than BCL names (`String`, `Int32`, `Boolean`, `Object`).

## API Documentation (Lean XML Doc Comments)

- **Required standard**: Place **triple-slash (`///`) XML documentation comments** directly above `public` and `internal` types, non-trivial methods, and constructors. Omit redundant summaries on self-explanatory properties.
- **Single-line paragraphs**: Keep each paragraph inside XML doc comments and comment blocks on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) for cleaner diffs.
- **Required XML tags**:
    - `<summary>` — concise contract summary for every documented symbol.
    - `<param name="...">` — description of every parameter.
    - `<returns>` — return value description for non-`void` methods.
    - `<exception cref="...">` — every exception intentionally thrown by the member.
    - `<remarks>` — additional behavior notes, thread-safety guarantees, or invariants where helpful.

## Architecture Defaults

- **Nullability & disposal**: Respect nullable reference types (`#nullable enable`), validate public method arguments with guard clauses (`ArgumentNullException.ThrowIfNull`), and dispose `IDisposable` resources with `using` declarations or blocks.
- **Async & parallelism**: Use `async`/`await` end-to-end with `CancellationToken` for I/O-bound work; prefer `Parallel.ForEach` / `Parallel.ForEachAsync` for CPU-bound or bounded concurrent work and guard shared state with `Interlocked` or `lock` (or concurrent collections).
- **Collections & strings**: Use `StringBuilder` when building strings inside loops, string interpolation for short formatted strings, and break multi-step LINQ queries across indented lines.

## Validation

1. Check nullability and guard clauses on external inputs and parsed data.
2. Inspect parallel loops and async methods for unsynchronized shared-state writes, missing `await`, or `.Result` / `.Wait()` deadlocks.
3. Confirm `IDisposable` resources use `using` and exceptions are caught specifically rather than swallowed.
4. Confirm `///` XML doc comments (`<summary>`, `<param>`, `<returns>`, `<exception cref="...">`, and `<remarks>` where helpful) exist on public/internal types, non-trivial methods, and constructors (skipping redundant property summaries).
5. Confirm **4-space indentation**, Allman braces, and naming against [the Microsoft C# style guide](./references/microsoft-csharp-style-guide.md) and [the coding conventions guide](./references/coding-conventions.md).

## Gotchas

- Blocking on async calls with `.Result` or `.Wait()` causes deadlocks in UI and synchronization-context hosts; propagate `async`/`await` instead.
- Relative file paths break across working directories; resolve relative paths explicitly against `AppContext.BaseDirectory` or a configured root using `Path.Combine`.
- Empty `catch` blocks hide real failures; catch specific exception types and log or rethrow with context (`throw;`, not `throw ex;`).

## Project Reality: BF2 (`.csx` Build Scripts)

When working on Project Reality BF2 CS-Script (`.csx`) build automation, asset validation, or map generation scripts, load these project-specific references instead of the general defaults:

- [PR:BF2 Microsoft C# style guide](./references/pr-microsoft-csharp-style-guide.md)
- [PR:BF2 coding conventions](./references/pr-coding-conventions.md)
- [PR:BF2 `.csx` patterns and boilerplates](./references/pr-patterns.md): Includes `ScriptUI`, `ScriptProgress`, and `ScriptResult`.
- [PR:BF2 API reference](./references/pr-api-reference.md): `Reality.BF2`, `Reality.Utils`, `Common/*.csx`, and UI/progress helpers.
