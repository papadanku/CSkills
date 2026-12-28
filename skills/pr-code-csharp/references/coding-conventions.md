# C# Coding Conventions

General conventions for naming, nullability, async code, and documentation in C# projects.

## Naming Patterns

- **Methods**: Use verb phrases (`LoadConfiguration`, `ValidateFile`). Suffix async methods returning `Task` or `Task<T>` with `Async` (`LoadConfigurationAsync`).
- **Booleans**: Prefix boolean variables, fields, and properties with `is`, `has`, `can`, or `should` (`isValid`, `hasHeader`, `canRetry`).
- **Enums**: Use singular names for standard enums and plural names for `[Flags]` enums; do not add `Enum` or `Flags` suffixes.
- **Acronyms**: Keep two-letter acronyms uppercase (`IO`), and capitalize only the first letter for longer acronyms (`Id`, `Xml`, `Http`).

## Nullability & Guard Clauses

- Enable nullable reference types (`#nullable enable`) in new files/projects.
- Validate public inputs up front with guard clauses:

```csharp
public void ProcessFile(string filePath)
{
    ArgumentNullException.ThrowIfNull(filePath);

    if (string.IsNullOrWhiteSpace(filePath))
    {
        throw new ArgumentException("File path cannot be empty.", nameof(filePath));
    }

    // Main processing logic follows.
}
```

## Async & Concurrency

- Accept a `CancellationToken cancellationToken = default` parameter in public async methods.
- Avoid `async void` except for UI event handlers; return `Task` or `Task<T>` so exceptions propagate.
- Never block on `Task` with `.Result` or `.Wait()` in library or UI code.
- Guard shared mutable state inside parallel loops with `lock`, `Interlocked`, or thread-safe collections (`ConcurrentBag<T>`, `ConcurrentDictionary<TKey, TValue>`).

## Comment Discipline

- Document *why* non-obvious decisions, invariants, or workarounds exist — not *what* the syntax does.
- Keep XML doc comments focused on contracts: summary, parameters, return values, and thrown exceptions.
