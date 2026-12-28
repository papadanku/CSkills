# Microsoft C# Coding Style Guide

Self-contained reference for Microsoft C# coding conventions and formatting rules, adapted with **4-space indentation** and Allman braces.

## 1. Identifier Naming

- **`PascalCase`**: Capitalize the first letter of every word. Use for:
    - Namespaces, classes, structs, records, and enums.
    - Interfaces (prefixed with `I`, e.g., `IAssetValidator`).
    - Methods, properties, events, and delegates.
    - Constants (public, internal, and private).
- **`camelCase`**: Lowercase first letter, capitalize subsequent words. Use for:
    - Method parameters and local variables.
    - Private and internal instance fields (prefixed with `_`, e.g., `_retryCount`).
    - Private static fields (prefixed with `s_`, e.g., `s_defaultTimeout`).
- **Clarity over brevity**: Prefer `missingItemCount` and `inputFilePath` over `cnt` or `fp`. Avoid single-letter names outside simple loop indices (`i`, `j`) and generic type parameters (`T`). No Hungarian notation (`strName`, `iCount`).

## 2. Layout & Formatting

- **4 spaces per indentation level**: Never use tabs.
- **One statement and one declaration per line**. Indent continuation lines by 4 spaces.
- **Allman braces**: Put opening `{` and closing `}` on their own lines, aligned with the containing statement. Always use braces for `if`, `else`, `for`, `foreach`, `while`, and `using` blocks, even for single-line bodies.
- **Blank lines**: Add at least one blank line between method and property definitions.
- **Spacing & parentheses**: Single spaces around binary operators (`=`, `+`, `==`, `&&`) and after commas; no spaces immediately inside parentheses. Use parentheses to make precedence explicit in complex conditions:

```csharp
if ((startX > endX) && (startX > previousX))
{
    return false;
}
```

## 3. Comments & Documentation

- Place comments on a **separate line**, not at the end of a code line.
- Start with an uppercase letter, end with a period, and put one space after `//`.
- Use XML doc comments (`/// <summary>...</summary>`) for public types, methods, and properties.

## 4. Language & Type Usage

- Use C# keywords (`string`, `int`, `bool`, `object`) rather than BCL names (`String`, `Int32`, `Boolean`, `Object`).
- Use `var` when the type is obvious from the right-hand side (`var builder = new StringBuilder();`); use explicit types otherwise (`int itemCount = 0;`).
- Use string interpolation (`$"Processed {current} of {total}"`) for short strings and `StringBuilder` inside loops.
- Use object initializers cleanly across multiple indented lines.
- Break multi-step LINQ pipelines across indented lines.
