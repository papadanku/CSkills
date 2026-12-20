# Google C++ Style Guide: C++20 Features, Libraries, Aliases & Control Flow

## C++20 modules

Do not use C++20 Modules.

C++20 introduces "modules", a new language feature designed as an alternative to textual inclusion of header files. It introduces three new keywords to support this: `module`, `export`, and `import`.

Modules are a big shift in how C++ is written and compiled, and we are still assessing how they may fit into Google's C++ ecosystem in the future. Furthermore, they are not currently well-supported by our build systems, compilers, and other tooling, and need further exploration as to the best practices when writing and using them.

## Coroutines

Only use C++20 coroutines via libraries that have been approved by your project leads.

#### Definition

C++20 introduced [coroutines](https://en.cppreference.com/w/cpp/language/coroutines.html): functions that can suspend and resume executing later. They are especially convenient for asynchronous programming, where they can provide substantial improvements over traditional callback-based frameworks.

Unlike most other programming languages (Kotlin, Rust, TypeScript, etc.), C++ does not provide a concrete implementation of coroutines. Instead, it requires users to implement their own awaitable type (using a [promise type](https://en.cppreference.com/w/cpp/language/coroutines#Promise)) which determines coroutine parameter types, how coroutines are executed, and allows running user-defined code during different stages of their execution.

#### Pros

- Coroutines can be used to implement safe and efficient libraries suited for specific tasks, such as asynchronous programming.
- Coroutines are syntactically almost identical to non-coroutine functions, which can make them substantially more readable than alternatives.
- The high degree of customization makes it possible to insert more detailed debugging information into coroutines, compared to alternatives.

#### Cons

- There is no standard coroutine promise type, and each user-defined implementation is likely going to be unique in some aspect.
- Because of load-bearing interactions between the return type, the various customizable hooks in the promise type, and compiler-generated code, coroutine semantics are extremely difficult to deduce from reading user code.
- The many customizable aspects of coroutines introduce a large number of pitfalls, especially around dangling references and race conditions.

In summary, designing a high-quality and interoperable coroutine library requires a large amount of difficult work, careful thought, and extensive documentation.

#### Decision

Use only coroutine libraries that have been approved for project-wide use by your project leads. Do not roll your own promise or awaitable types.

## Range Factories, Adaptors, and Views

Do not use range factories or adaptors ("views"), nor define your own. Do not use the `|` (bitwise-or) operator on ranges as a "pipe" operation.

#### Definition

C++20 introduced range "factories" and "adaptors" (collectively known as "views"), such as `std::views::filter` and `std::views::transform`. These construct lazily-evaluated "pull"-based sequence transformations, and are often composed using `|` as a shell-style "pipe" syntax.

#### Pros

- Views provide a concise, declarative syntax for composing sequence transformations, avoiding verbose nested loops and boilerplate temporary variables.
- Lazy evaluation avoids intermediate container allocations and skips unnecessary computation when only a subset of elements is consumed (e.g., if stopping after some number of items).
- Range factories (such as `std::views::iota` or `std::views::istream`) allow representing and operating on infinite or dynamically generated sequences that cannot be stored in memory.

#### Cons

- Views are prone to unexpected mutation during iteration. Because many views contain cached state to satisfy iterator category requirements, iterating over a view can mutate the view object, making some views non-const iterable and causing subtle bugs if a view is iterated multiple times or across threads. (In particular, the view's `begin()` function may internally cache its result if it can't otherwise be guaranteed to be constant-time.)
- Views have complex lifetime semantics, making them susceptible to lifetime and dangling reference bugs. Chaining views over temporary containers or capturing references in view pipelines easily results in undefined behavior.
- Composing multiple views produces deeply nested template types. This creates substantial compile-time overhead, and generates voluminous, impenetrable compiler diagnostics when errors occur.
- Compilers often struggle to optimize through layers of lazy iterator wrappers, frequently resulting in worse runtime performance and larger code size than simple loops or eager transformations.
- The use of `operator|` to chain range adaptors or functions may be surprising to readers, and violates the long-standing [Operator Overloading](#Operator_Overloading) rules against operator overloading with surprising semantics (which even explicitly call out use of bitwise-or "as a shell-style pipe" as an anti-pattern).

#### Decision

Concretely:

- Do not use anything in the `std::ranges::views` or `std::views` namespaces (e.g., `std::views::filter`, `std::views::iota`, etc.).
- Do not use any symbols in the `std::ranges` namespace containing the word `view` in their name (e.g., `std::ranges::filter_view`, `std::ranges::view`, `std::ranges::view_interface`, etc.).
- Do not use `operator|` with ranges to pipe ranges into functions or compose adaptors (e.g., do not write `range | func` or `func1 | func2`). Call functions using standard function call syntax.

Other APIs defined in `<ranges>` or `std::ranges` are permitted. For avoidance of doubt: the use of the range-constructor `std::ranges::subrange` is permitted, even though it is implemented as a subtype of `view_interface`.

To filter, transform, or process sequences of data, use standard range-based for loops, or eager algorithms (e.g. `std::ranges::transform`).

```cpp
// Do not use range views or adaptors:
auto evens = std::views::filter(my_vector, IsEven);

// Do not use operator| to pipe ranges:
auto results = my_vector | std::views::filter(IsEven);

// Do not use view types directly:
std::ranges::filter_view evens(my_vector, IsEven);

// Do not define custom view types:
class MyView : public std::ranges::view_interface<MyView> { ... };
```

```cpp
// Pass a container directly to an eager algorithm, with projections if needed:
std::ranges::sort(users, {}, GetUsername);

// Adapt an iterator pair into a range using subrange:
auto sub = std::ranges::subrange(it, my_vector.end());
std::ranges::for_each(sub, ProcessItem);

// Filter and process using a normal for-loop:
for (const auto& item : my_vector) {
  if (IsEven(item)) {
    ProcessItem(item);
  }
}
```

## Disallowed standard library features

Some modern C++ library functionality encourages coding practices that hamper readability - for example by removing checked redundancy (such as type names) that may be helpful to readers, or by encouraging template metaprogramming. Other extensions duplicate functionality available through existing mechanisms, which may lead to confusion and conversion costs.

#### Decision

The following C++ standard library features may not be used:

- Compile-time rational numbers (`<ratio>`), because of concerns that it's tied to a more template-heavy interface style.
- The `<cfenv>` and `<fenv.h>` headers, because many compilers do not support those features reliably.
- The `<filesystem>` header, which does not have sufficient support for testing, and suffers from inherent security vulnerabilities.

## Third-party Libraries

When choosing to use third-party libraries, be consistent with the code around you.

#### Definition

A third-party library is a library that is not primarily developed in the same repository as your code.

#### Pros

- Reusing high-quality third-party libraries can avoid vast amounts of work duplicating their functionality.
- Some third-party libraries are so well-established in their problem domain that avoiding them would actually make the code harder to read.

#### Cons

- Third-party libraries may have different programming practices than ours. In some cases this can be "viral", making it harder for code that uses the library to follow our style and programming practices.
- Third-party libraries can carry many hidden support burdens, such as license compliance, monitoring and patching vulnerabilities, and dealing with breaking changes from upstream.

#### Decision

When choosing a library to solve a particular problem, first check if there's already a library that your codebase typically uses for that kind of problem. If so, use it. If not, prefer libraries from the following sources, in roughly decreasing order of priority:

- [Abseil](https://abseil.io/) .
- The C++ standard library (except as discussed [here](#Disallowed_Stdlib))
- Existing first-party libraries in the codebase.
- Third-party libraries

If you choose to use a third-party library, make sure to follow your codebase's policies for third-party code.

## Nonstandard Extensions

Nonstandard extensions to C++ may not be used unless otherwise specified.

#### Definition

Compilers support various extensions that are not part of standard C++. Such extensions include GCC's `__attribute__`, intrinsic functions such as `__builtin_prefetch` or SIMD, `#pragma`, inline assembly, `__COUNTER__`, `__PRETTY_FUNCTION__`, compound statement expressions (e.g., `foo = ({ int x; Bar(&x); x })`, variable-length arrays and `alloca()`, and the "[Elvis Operator](https://en.wikipedia.org/wiki/Elvis_operator)" `a?:b`.

#### Pros

- Nonstandard extensions may provide useful features that do not exist in standard C++.
- Important performance guidance to the compiler can only be specified using extensions.

#### Cons

- Nonstandard extensions do not work in all compilers. Use of nonstandard extensions reduces portability of code.
- Even if they are supported in all targeted compilers, the extensions are often not well-specified, and there may be subtle behavior differences between compilers.
- Nonstandard extensions add features to the language that a reader must know to understand the code.
- Nonstandard extensions require additional work to port across architectures.

#### Decision

Do not use nonstandard extensions. You may use portability wrappers that are implemented using nonstandard extensions, so long as those wrappers are provided by a designated project-wide portability header.

## Aliases

Public aliases are for the benefit of an API's user, and should be clearly documented.

#### Definition

There are several ways to create names that are aliases of other entities:

```cpp
using Bar = Foo;
typedef Foo Bar;  // But prefer `using` in C++ code.
using ::other_namespace::Foo;
using enum MyEnumType;  // Creates aliases for all enumerators in MyEnumType.
```

In new code, `using` is preferable to `typedef`, because it provides a more consistent syntax with the rest of C++ and works with templates.

Like other declarations, aliases declared in a header file are part of that header's public API unless they're in a function definition, in the private portion of a class, or in an explicitly-marked internal namespace. Aliases in such areas or in `.cc` files are implementation details (because client code can't refer to them), and are not restricted by this rule.

#### Pros

- Aliases can improve readability by simplifying a long or complicated name.
- Aliases can reduce duplication by naming in one place a type used repeatedly in an API, which *might* make it easier to change the type later.

#### Cons

- When placed in a header where client code can refer to them, aliases increase the number of entities in that header's API, increasing its complexity.
- Clients can easily rely on unintended details of public aliases, making changes difficult.
- It can be tempting to create a public alias that is only intended for use in the implementation, without considering its impact on the API, or on maintainability.
- Aliases can create risk of name collisions.
- Aliases can reduce readability by giving a familiar construct an unfamiliar name.
- Type aliases can create an unclear API contract: it is unclear whether the alias is guaranteed to be identical to the type it aliases, to have the same API, or only to be usable in specified narrow ways.

#### Decision

Don't put an alias in your public API just to save typing in the implementation; do so only if you intend it to be used by your clients.

When defining a public alias, document the intent of the new name, including whether it is guaranteed to always be the same as the type it's currently aliased to, or whether a more limited compatibility is intended. This lets the user know whether they can treat the types as substitutable or whether more specific rules must be followed, and can help the implementation retain some degree of freedom to change the alias.

Don't put namespace aliases in your public API. (See also [Namespaces](#Namespaces).)

For example, these aliases document how they are intended to be used in client code:

```cpp
namespace mynamespace {
// Used to store field measurements. DataPoint may change from Bar* to some internal type.
// Client code should treat it as an opaque pointer.
using DataPoint = ::foo::Bar*;

// A set of measurements. Just an alias for user convenience.
using TimeSeries = std::unordered_set<DataPoint, std::hash<DataPoint>, DataPointComparator>;
}  // namespace mynamespace
```

These aliases don't document intended use, and half of them aren't meant for client use:

```cpp
namespace mynamespace {
// Bad: none of these say how they should be used.
using DataPoint = ::foo::Bar*;
using ::std::unordered_set;  // Bad: just for local convenience
using ::std::hash;           // Bad: just for local convenience
typedef unordered_set<DataPoint, hash<DataPoint>, DataPointComparator> TimeSeries;
}  // namespace mynamespace
```

However, local convenience aliases are fine in function definitions, `private` sections of classes, explicitly-marked internal namespaces, and in `.cc` files:

```cpp
// In a .cc file
using ::foo::Bar;
```

## Switch Statements

If not conditional on an enumerated value, switch statements should always have a `default` case (in the case of an enumerated value, the compiler will warn you if any values are not handled). If the default case should never execute, treat this as an error. For example:

```cpp
switch (var) {
  case 0: {
    ...
    break;
  }
  case 1: {
    ...
    break;
  }
  default: {
    LOG(FATAL) << "Invalid value in switch statement: " << var;
  }
}
```

Fall-through from one case label to another must be annotated using the `[[fallthrough]];` attribute. `[[fallthrough]];` should be placed at a point of execution where a fall-through to the next case label occurs. A common exception is consecutive case labels without intervening code, in which case no annotation is needed.

```cpp
switch (x) {
  case 41:  // No annotation needed here.
  case 43:
    if (dont_be_picky) {
      // Use this instead of or along with annotations in comments.
      [[fallthrough]];
    } else {
      CloseButNoCigar();
      break;
    }
  case 42:
    DoSomethingSpecial();
    [[fallthrough]];
  default:
    DoSomethingGeneric();
    break;
}
```

## Google-Specific Magic

There are various tricks and utilities that we use to make C++ code more robust, and various ways we use C++ that may differ from what you see elsewhere.

### cpplint

Use `cpplint.py` to detect style errors.

`cpplint.py` is a tool that reads a source file and identifies many style errors. It is not perfect, and has both false positives and false negatives, but it is still a valuable tool.

Some projects have instructions on how to run `cpplint.py` from their project tools. If the project you are contributing to does not, you can download [`cpplint.py`](https://raw.githubusercontent.com/cpplint/cpplint/HEAD/cpplint.py) separately.

## Inclusive Language

In all code, including naming and comments, use inclusive language and avoid terms that other programmers might find disrespectful or offensive (such as "master" and "slave", "blacklist" and "whitelist", or "redline"), even if the terms also have an ostensibly neutral meaning. Similarly, use gender-neutral language unless you're referring to a specific person (and using their pronouns). For example, use "they"/"them"/"their" for people of unspecified gender ([even when singular](https://apastyle.apa.org/style-grammar-guidelines/grammar/singular-they)), and "it"/"its" for software, computers, and other things that aren't people.
