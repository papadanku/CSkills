---
name: pr-code-cpp
description: Expert assistant for general C++20 development following the Google C++ Style Guide with 4-space indentation. Use when debugging, drafting, documenting, consulting, refactoring, or writing C++ code for tools, libraries, native extensions, or performance-critical systems.
license: Apache-2.0 (Code Snippets)
---

# C++ Expert Assistant (`pr-code-cpp`)

Debug, author, document, and refactor C++20 code following the Google C++ Style Guide conventions (adapted to **4-space indentation**). Focused, single-level code-snippet reference guides in `references/` label examples as `Good Code`, `Bad Code`, and `Neutral Code` so only the relevant snippets load into context.

## When to Use

- Writing, refactoring, or auditing C++20 headers (`.h`) and implementation files (`.cc` / `.cpp`).
- Hunting lifetime, ownership, dangling-reference, static init/destruction order, implicit conversion, or thread-safety bugs.
- Reviewing code for Google C++ Style Guide compliance (`clang-format` / `cpplint`), naming consistency, and API clarity.

## Directory

All code-snippet reference guides live one level deep in `references/`:

- Header files:
    - [The C++ header files guide](./references/cpp-header-files.md): Load for `#define` guard, forward declaration, header-defined function, and `#include` order examples.
- Scoping:
    - [The C++ namespaces and linkage guide](./references/cpp-scoping-namespaces-and-linkage.md): Load for namespaces, namespace aliases, nested namespaces, and unnamed namespaces / internal linkage.
    - [The C++ variables scoping guide](./references/cpp-scoping-variables.md): Load for local variable scope/initialization, static/global destruction and initialization, and `thread_local` examples.
- Classes and functions:
    - [The C++ classes and functions guide](./references/cpp-classes-and-functions.md): Load for `explicit` conversions, copyable/movable/non-copyable classes, function overloading, and trailing return type examples.
- Other C++ features:
    - [The C++ memory, RTTI, macros, and sizeof guide](./references/cpp-features-memory-rtti-macros.md): Load for `std::unique_ptr` ownership, RTTI anti-patterns, 64-bit portability, macros, and `sizeof` examples.
    - [The C++ type deduction and initialization guide](./references/cpp-features-type-deduction-and-init.md): Load for `auto`, structured bindings, CTAD, and C++20 designated initializer examples.
    - [The C++ lambdas, concepts, and ranges guide](./references/cpp-features-lambdas-concepts-ranges.md): Load for lambda captures, concepts/constraints anti-patterns, and range views vs. eager algorithm examples.
    - [The C++ aliases and switch statements guide](./references/cpp-features-aliases-and-switch.md): Load for public/local `using` aliases and `switch` / `[[fallthrough]]` examples.
- Naming and comments:
    - [The C++ naming conventions guide](./references/cpp-naming.md): Load for examples of types, variables, class/struct members, constants, functions, enumerators, and macros.
    - [The C++ comments guide](./references/cpp-comments.md): Load for class, function, variable, argument, implementation, and `TODO` comment examples.
- Formatting:
    - [The C++ functions and calls formatting guide](./references/cpp-formatting-functions-and-calls.md): Load for function declarations, lambdas, floating-point literals, calls, and braced initializer list formatting.
    - [The C++ statements and expressions formatting guide](./references/cpp-formatting-statements-and-expressions.md): Load for loops/branches, pointer/reference spacing, boolean wrapping, `return` values, and variable/array initialization.
    - [The C++ directives, classes, and whitespace formatting guide](./references/cpp-formatting-directives-classes-whitespace.md): Load for preprocessor directives, class layout, constructor initializer lists, namespace indentation, and horizontal whitespace.

## Code Style & Readability Rules

- **No code golfing**: Prefer clear, direct code over clever templates, dense lambdas, or opaque `auto` deduction.
- **Indentation & layout**: Use **4 spaces per indentation level** (no tabs), an **80-character line limit** for code (no hard-wrap limit for single-line comment/docstring paragraphs), spaces around control-flow keywords and binary operators, and pointer/reference qualifiers attached to the type (`char* c`, `const std::string& str`).
- **Naming conventions**:
    - **Types & concepts**: `PascalCase` (`MyExcitingClass`, `UrlTableProperties`).
    - **Functions**: `PascalCase` (`AddTableEntry()`), with `snake_case` allowed for simple accessors/mutators (`count()`, `set_count()`).
    - **Variables & struct members**: `snake_case` (`table_name`).
    - **Class data members**: `snake_case_` with trailing underscore (`table_name_`).
    - **Constants & enumerators**: `kPascalCase` (`kDaysInAWeek`, `kOk`).
    - **Namespaces & filenames**: `snake_case` (`my_project`, `my_useful_class.h` / `.cc`).
    - **Macros** (when unavoidable): `PROJECT_UPPER_SNAKE_CASE`.
- **Standard C++20 target**: Default to C++20 without C++23 features or non-standard compiler extensions. Prefer `nullptr`, `'\0'`, `static_cast` / brace init, `constexpr` / `constinit`, `int` and exact-width integers (`int64_t`, `uint32_t`), and `using` aliases over `typedef`.

## API Documentation (Doxygen)

- **Required standard**: Document declarations in header (`.h`/`.hpp`) files and standalone source definitions with **Doxygen-style comments** (`/** ... */` or `///`).
- **Single-line paragraphs**: Keep each paragraph inside Doxygen comments and comment blocks on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) for cleaner diffs.
- **Required Doxygen tags**:
    - `@brief` — concise one-line summary of the class, function, member, or constant.
    - `@param` — description of each parameter.
    - `@return` — description of the return value (for non-`void` functions).
    - `@throws` / `@exception` — any exception that may be thrown (when exceptions are enabled).
    - `@note` — lifetime requirements, ownership notes, thread-safety guarantees, or important caveats.

## Key Patterns & Architecture

- **Headers & scoping**: Every implementation file has a matching self-contained header with `<PROJECT>_<PATH>_<FILE>_H_` include guards, ordered `#include` groups, and code inside a project namespace (no `using namespace` directives). Use unnamed namespaces or `static` in `.cc` files for internal linkage.
- **Ownership & error handling**: Prefer single ownership via `std::unique_ptr`, return values over output parameters, and explicit error-handling strategies instead of C++ exceptions (unless the project explicitly enables exceptions).
- **Classes**: Use `struct` only for passive data carriers with public fields and no invariants. Explicitly declare or delete copy/move operations, mark single-argument constructors and conversion operators `explicit`, keep data members `private`, and annotate virtual overrides with `override` or `final`.

## Validation

1. Verify every header is self-contained with include guards and clean `#include` ordering.
2. Check ownership, lifetime, signed/unsigned comparisons, and `const` thread-safety.
3. Confirm Doxygen-style comments (`/** ... */` or `///` with `@brief`, `@param`, `@return`, `@throws`/`@exception`, `@note`) are placed directly above declarations in headers or standalone definitions.
4. Confirm **4-space indentation**, 80-character code line limits (with single-line comment paragraphs), and naming conventions against `## Directory`.

## Gotchas

- The upstream Google C++ Style Guide snippets in `references/` use 2-space indentation; always emit **4 spaces** in generated or edited code.
- Preserve local repository consistency when editing existing code that deviates from strict Google style (for example, MSVC/Win32/COM interop or `.cpp` extensions).
- Never introduce `using namespace` in headers or assume RTTI/exceptions are enabled without checking the project build config.

## Project Reality: BF2 Scope

When working in the Project Reality BF2 workspace (engine tools, plugins, native extensions, performance-critical systems):

- Follow the same C++20 and Google C++ Style Guide conventions (4-space indentation) and reference files above.
- Prioritize lifetime safety, ownership clarity, ABI/engine-boundary stability, and zero-overhead abstractions for native extensions.
