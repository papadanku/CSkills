---
name: code-csharp
description: Expert assistant for general C# development following Microsoft C# coding conventions with 4-space indentation and Allman braces. Use when debugging, drafting, documenting, consulting, refactoring, or writing C# applications, libraries, tools, or scripts.
---

# C# Expert Assistant (`code-csharp`)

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

## Architecture Defaults

- **Nullability & disposal**: Respect nullable reference types (`#nullable enable`), validate public method arguments with guard clauses (`ArgumentNullException.ThrowIfNull`), and dispose `IDisposable` resources with `using` declarations or blocks.
- **Async & parallelism**: Use `async`/`await` end-to-end with `CancellationToken` for I/O-bound work; prefer `Parallel.ForEach` / `Parallel.ForEachAsync` for CPU-bound or bounded concurrent work and guard shared state with `Interlocked` or `lock` (or concurrent collections).
- **Collections & strings**: Use `StringBuilder` when building strings inside loops, string interpolation for short formatted strings, and break multi-step LINQ queries across indented lines.

## Validation

1. Check nullability and guard clauses on external inputs and parsed data.
2. Inspect parallel loops and async methods for unsynchronized shared-state writes, missing `await`, or `.Result` / `.Wait()` deadlocks.
3. Confirm `IDisposable` resources use `using` and exceptions are caught specifically rather than swallowed.
4. Confirm **4-space indentation**, Allman braces, and naming against [the Microsoft C# style guide](./references/microsoft-csharp-style-guide.md) and [the coding conventions guide](./references/coding-conventions.md).

## Gotchas

- Blocking on async calls with `.Result` or `.Wait()` causes deadlocks in UI and synchronization-context hosts; propagate `async`/`await` instead.
- Relative file paths break across working directories; resolve relative paths explicitly against `AppContext.BaseDirectory` or a configured root using `Path.Combine`.
- Empty `catch` blocks hide real failures; catch specific exception types and log or rethrow with context (`throw;`, not `throw ex;`).
