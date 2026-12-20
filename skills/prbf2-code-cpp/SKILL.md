---
name: prbf2-code-cpp
description: Expert assistant for C++ in Project Reality BF2 development. Use when debugging, drafting, documenting, consulting, refactoring, or writing C++20 code following the Google C++ Style Guide for engine tools, plugins, native extensions, and performance-critical systems in the Project Reality workspace.
---

# C++ Expert Assistant (`prbf2-code-cpp`)

This skill provides comprehensive, expert-level assistance for developing, debugging, drafting, documenting, and consulting on C++ code in the Project Reality BF2 workspace. It is anchored in the complete Google C++ Style Guide (targeting C++20), cleaned of non-standard markup, unwrapped into readable paragraphs, and chunked into focused, single-level reference guides so only the relevant rules are loaded into context.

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
- **Indentation & Layout**: Use **4 spaces per indentation level** (no tabs; note that the upstream Google C++ Style Guide reference documents 2 spaces), an **80-character line limit**, spaces around control-flow keywords and binary operators, and pointer/reference qualifiers attached to the type (`char* c`, `const std::string& str`).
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
- **Formatting & Windows Interop**: Keep `#include`s and preprocessor directives flush-left, indent `public:`/`protected:`/`private:` by 1 space, and follow the Windows Code exception rules only when interfacing with MSVC, Win32, or COM APIs.

## Directory

All reference guides live one level deep in `references/`:

- [Background & C++ Version](references/google-cpp-background-and-version.md): Load for style guide philosophy, core trade-offs, and the C++20 target version policy.
- [Header Files](references/google-cpp-header-files.md): Load for self-contained headers, `#define` guards, include-what-you-use, forward declarations, inline functions, and `#include` ordering.
- [Scoping, Namespaces & Local Variables](references/google-cpp-scoping-namespaces.md): Load for namespace rules, internal linkage, nonmember vs. static member functions, and local variable placement.
- [Static, Global & `thread_local` Variables](references/google-cpp-scoping-static-and-thread-local.md): Load for static storage duration rules, trivial destructibility, constant initialization, and `thread_local` safety.
- [Classes - Constructors, Conversions & Copy/Move](references/google-cpp-classes-basics.md): Load for constructor work restrictions, `explicit` conversions, and copyable/movable/non-copyable class APIs.
- [Classes - Structs, Inheritance, Operators & Layout](references/google-cpp-classes-design.md): Load for `struct` vs. `class` vs. tuples, inheritance, operator overloading, access control, and declaration order.
- [Functions](references/google-cpp-functions.md): Load for input/output parameters, parameter ordering, short functions, overloading, default arguments, and trailing return types.
- [Ownership, References, Friends & Exceptions](references/google-cpp-ownership-and-references.md): Load for smart pointers, rvalue/forwarding references, `friend` usage, exception bans, and `noexcept`.
- [RTTI, Casting, Streams & Preincrement](references/google-cpp-rtti-casting-and-streams.md): Load for RTTI alternatives, C++-style casts, stream guidelines, and prefix increment/decrement.
- [`const`, Types, Portability & Macros](references/google-cpp-types-const-and-macros.md): Load for `const`/`constexpr`/`constinit`/`consteval`, integer and float types, portability, macros, `nullptr`, and `sizeof`.
- [Type Deduction, CTAD & Designated Initializers](references/google-cpp-type-deduction.md): Load for `auto`, structured bindings, return/parameter deduction, CTAD, and C++20 designated initializers.
- [Lambdas, Template Metaprogramming & Concepts](references/google-cpp-lambdas-and-templates.md): Load for lambda captures, template complexity limits, and C++20 concepts/constraints.
- [C++20 Features, Libraries, Aliases & Control Flow](references/google-cpp-modern-cpp20-features.md): Load for modules, coroutines, range views bans, disallowed stdlib headers, third-party libraries, nonstandard extensions, aliases, `switch`, `cpplint`, and inclusive language.
- [Naming](references/google-cpp-naming.md): Load for naming rules covering files, types, concepts, variables, constants, functions, namespaces, enums, template parameters, macros, aliases, and exceptions.
- [Comments](references/google-cpp-comments.md): Load for comment style, file/class/function/variable/implementation comments, punctuation, and `TODO` formatting.
- [Formatting - Line Length, Functions & Calls](references/google-cpp-formatting-structure.md): Load for the 80-column limit, non-ASCII characters, spaces vs. tabs, function signatures, lambda formatting, float literals, calls, and braced-init lists.
- [Formatting - Statements, Pointers & Expressions](references/google-cpp-formatting-statements.md): Load for loops/branches, pointer/reference spacing, boolean wrapping, `return` values, and variable/array initialization.
- [Formatting - Directives, Classes & Whitespace](references/google-cpp-formatting-classes-and-whitespace.md): Load for preprocessor directives, class layout, constructor initializer lists, namespace indentation, and horizontal/vertical whitespace.
- [Exceptions to the Rules](references/google-cpp-exceptions-to-rules.md): Load for modifying existing non-conformant code and Windows/MSVC/COM-specific exceptions.
