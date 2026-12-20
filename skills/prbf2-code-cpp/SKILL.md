---
name: prbf2-code-cpp
description: Expert assistant for C++ in Project Reality BF2 development. Use when debugging, drafting, documenting, consulting, refactoring, or writing C++20 code following the Google C++ Style Guide for engine tools, plugins, native extensions, and performance-critical systems in the Project Reality workspace.
license: Apache-2.0 (Code Snippets)
---

# C++ Expert Assistant (`prbf2-code-cpp`)

This skill provides comprehensive, expert-level assistance for developing, debugging, drafting, documenting, and consulting on C++ code in the Project Reality BF2 workspace. It pairs core C++20 style rules with focused, single-level code-snippet reference guides labeled as `Good Code`, `Bad Code`, and `Neutral Code` so only the relevant examples are loaded into context.

## Core Capabilities

- **Debugging & Bug Hunting**:
    - Identifies lifetime, ownership, dangling-reference, and static initialization/destruction order bugs.
    - Detects implicit conversion traps, unsigned/signed comparison bugs, undefined behavior, and unsafe casts.
    - Flags thread-safety risks in `const` methods, `thread_local` destructors, and shared state.
- **Code Drafting & Generation**:
    - Produces clean, readable C++20 code with self-contained headers, `#define` guards, explicit ownership (`std::unique_ptr`), and proper class copy/move declarations.
    - Avoids banned or discouraged constructs (C++ exceptions, RTTI, C++20 modules, range views/pipes, non-standard extensions, and unnecessary macros).
- **Documentation & Architecture Analysis**:
    - Writes clear file, class/struct, function, variable, and implementation comments focused on intent, invariants, ownership, and thread-safety assumptions.
    - Recommends clean separation between headers (`.h`) and implementation files (`.cc`), minimal forward declarations, and focused functions.
- **Consulting & Refactoring**:
    - Audits existing C++ code for style compliance (`cpplint` / `clang-format`), naming consistency, portability, and API clarity.
    - Balances strict style adherence with local consistency when modifying existing non-conformant or Windows/MSVC code.

## Code Style & Readability Rules

- **No Code Golfing**: Optimize for the reader, not the writer. Prefer clear, direct code over clever templates, dense lambdas, or opaque type deduction.
- **Indentation & Layout**: Use **4 spaces per indentation level** (no tabs; note that the upstream Google C++ Style Guide reference snippets use 2 spaces), an **80-character line limit**, spaces around control-flow keywords and binary operators, and pointer/reference qualifiers attached to the type (`char* c`, `const std::string& str`).
- **Naming Conventions**:
    - **Types & Concepts**: `PascalCase` (`MyExcitingClass`, `UrlTableProperties`).
    - **Functions**: `PascalCase` (`AddTableEntry()`), with `snake_case` allowed for simple accessors/mutators (`count()`, `set_count()`).
    - **Variables & Struct Members**: `snake_case` (`table_name`).
    - **Class Data Members**: `snake_case_` with a trailing underscore (`table_name_`).
    - **Constants & Enumerators**: `kPascalCase` (`kDaysInAWeek`, `kOk`).
    - **Namespaces & Filenames**: `snake_case` (`my_project`, `my_useful_class.h` / `.cc`).
    - **Macros** (when unavoidable): `PROJECT_UPPER_SNAKE_CASE`.
- **Standard C++20 Target**: Target C++20 without C++23 features or non-standard compiler extensions. Prefer `nullptr`, `'\0'`, `static_cast`/brace init, `constexpr`/`constinit`, `int` and exact-width integers (`int64_t`, `uint32_t`), and `using` aliases over `typedef`.

## Key Patterns & Architecture

- **Headers & Scoping**: Every `.cc` file has a matching self-contained `.h` file with `<PROJECT>_<PATH>_<FILE>_H_` include guards, ordered `#include` groups, and code inside a project namespace (no `using namespace` directives). Use unnamed namespaces or `static` in `.cc` files for internal linkage.
- **Ownership & Error Handling**: Prefer single ownership via `std::unique_ptr`, return values over output parameters, and explicit error-handling strategies instead of C++ exceptions.
- **Classes**: Use `struct` only for passive data carriers with public fields and no invariants. Explicitly declare or delete copy/move operations, mark single-argument constructors and conversion operators `explicit`, keep data members `private`, and annotate virtual overrides with `override` or `final`.
- **Formatting & Windows Interop**: Keep `#include`s and preprocessor directives flush-left, indent `public:`/`protected:`/`private:` by 1 space, and follow Windows Code exception rules only when interfacing with MSVC, Win32, or COM APIs.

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
