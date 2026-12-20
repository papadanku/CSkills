# Google C++ Style Guide: Header Files

In general, every `.cc` file should have an associated `.h` file. There are some common exceptions, such as unit tests and small `.cc` files containing just a `main()` function.

Correct use of header files can make a huge difference to the readability, size and performance of your code.

The following rules will guide you through the various pitfalls of using header files.

## Self-contained Headers

Header files should be self-contained (compile on their own) and end in `.h`. Non-header files that are meant for inclusion should end in `.inc` and be used sparingly.

All header files should be self-contained. Users and refactoring tools should not have to adhere to special conditions to include the header. Specifically, a header should have [header guards](#The__define_Guard) and include all other headers it needs.

When a header declares inline functions or templates that clients of the header will instantiate, the inline functions and templates must also have definitions in the header, either directly or in files it includes. Do not move these definitions to separately included header (`-inl.h`) files; this practice was common in the past, but is no longer allowed. When all instantiations of a template occur in one `.cc` file, either because they're [explicit](https://en.cppreference.com/w/cpp/language/class_template#Explicit_instantiation) or because the definition is accessible to only the `.cc` file, the template definition can be kept in that file.

There are rare cases where a file designed to be included is not self-contained. These are typically intended to be included at unusual locations, such as the middle of another file. They might not use [header guards](#The__define_Guard), and might not include their prerequisites. Name such files with the `.inc` extension. Use sparingly, and prefer self-contained headers when possible.

## The #define Guard

All header files should have `#define` guards to prevent multiple inclusion. The format of the symbol name should be `<PROJECT>_<PATH>_<FILE>_H_`.

To guarantee uniqueness, they should be based on the full path in a project's source tree. For example, the file `foo/src/bar/baz.h` in project `foo` should have the following guard:

```cpp
#ifndef FOO_BAR_BAZ_H_
#define FOO_BAR_BAZ_H_

...

#endif  // FOO_BAR_BAZ_H_
```

## Include What You Use

If a source or header file refers to a symbol defined elsewhere, the file should directly include a header file which properly intends to provide a declaration or definition of that symbol. It should not include header files for any other reason.

Do not rely on transitive inclusions. This allows people to remove no-longer-needed `#include` statements from their headers without breaking clients. This also applies to related headers - `foo.cc` should include `bar.h` if it uses a symbol from it even if `foo.h` includes `bar.h`.

## Forward Declarations

Avoid using forward declarations where possible. Instead, [include the headers you need](#Include_What_You_Use).

#### Definition

A "forward declaration" is a declaration of an entity without an associated definition.

```cpp
// In a C++ source file:
class B;
void FuncInB();
extern int variable_in_b;
ABSL_DECLARE_FLAG(flag_in_b);
```

#### Pros

- Forward declarations can save compile time, as `#include`s force the compiler to open more files and process more input.
- Forward declarations can save on unnecessary recompilation. `#include`s can force your code to be recompiled more often, due to unrelated changes in the header.

#### Cons

- Forward declarations can hide a dependency, allowing user code to skip necessary recompilation when headers change.
- A forward declaration as opposed to an `#include` statement makes it difficult for automatic tooling to discover the module defining the symbol.
- A forward declaration may be broken by subsequent changes to the library. Forward declarations of functions and templates can prevent the header owners from making otherwise-compatible changes to their APIs, such as widening a parameter type, adding a template parameter with a default value, or migrating to a new namespace.
- Forward declaring symbols from namespace `std::` yields undefined behavior.
- It can be difficult to determine whether a forward declaration or a full `#include` is needed. Replacing an `#include` with a forward declaration can silently change the meaning of code:

    ```cpp
    // b.h:
    struct B {};
    struct D : B {};

    // good_user.cc:
    #include "b.h"
    void f(B*);
    void f(void*);
    void test(D* x) { f(x); }  // Calls f(B*)
    ```

    If the `#include` was replaced with forward decls for `B` and `D`, `test()` would call `f(void*)`.

- Forward declaring multiple symbols from a header can be more verbose than simply `#include`ing the header.

- Structuring code to enable forward declarations (e.g., using pointer members instead of object members) can make the code slower and more complex.

#### Decision

Do not use forward declarations of entities that your project does not own.

For entities that you do own:

- Try to make the header for a declaration cheap enough to easily include it directly.
- If the full header is too expensive to include, try to speed up the header's compilation.
- If your best engineering judgment is that a forward declaration is a better way to fix a slowdown, exercise that judgment and use a forward declaration.

## Defining Functions in Header Files

Include the definition of a function at its point of declaration in a header file only when the definition is short. If the definition otherwise has a reason be in the header, put it in an internal part of the file. If necessary to make the definition ODR-safe, mark it with an `inline` specifier.

#### Definition

Functions defined in header files are sometimes referred to as "inline functions", which is a somewhat overloaded term that refers to several distinct but overlapping situations:

1. A *textually inline* symbol's definition is exposed to the reader at the point of declaration.
2. A function or variable defined in a header file is *expandable inline* since its definition is available for [inline expansion](https://en.wikipedia.org/wiki/Inline_expansion) by the compiler, which can lead to more efficient object code.
3. *ODR-safe* entities do not violate the ["One Definition Rule"](https://en.cppreference.com/w/cpp/language/definition), which often requires the [inline](https://en.cppreference.com/w/cpp/language/inline) keyword for things defined in header files .

While functions tend to be a more common source of confusion, these definitions apply to variables as well, and so do the rules here.

#### Pros

- Defining a function textually in-line reduces boilerplate code for simple functions like accessors and mutators.
- As noted above, function definitions in header files *can* lead to more efficient object code for small functions due to inline expansion by the compiler.
- Function templates and `constexpr` functions generally need to be defined in the header file that declares them (but not necessarily the public part).

#### Cons

- Embedding a function definition in the public API makes the API harder to skim, and incurs cognitive overhead for readers of that API- the more complex the function the higher the cost.
- Public definitions expose implementation details that are at best harmless and often extraneous.

#### Decision

Only define a function at its public declaration if it is short, say, 10 lines or fewer. Put longer function bodies in the `.cc` file unless they must be in the header for performance or technical reasons.

Even if a definition must be in the header, this is not a sufficient reason to put it within the public part. Instead, the definition can be in an internal part of the header, such as the [private](#Access_Control) section of a class, within a namespace that includes the word `internal`, or below a comment like `// Implementation details only below here`.

Once a definition is in a header file, it must be ODR-safe by having the `inline` specifier or being implicitly specified inline by being a function template or defined in a class body when first declared.

```cpp
template <typename T>
class Foo {
 public:
  int bar() { return bar_; }

  void MethodWithHugeBody();

 private:
  int bar_;
};

// Implementation details only below here

template <typename T>
void Foo<T>::MethodWithHugeBody() {
  ...
}
```

## Names and Order of Includes

Include headers in the following order: Related header, C system headers, C++ standard library headers, other libraries' headers, your project's headers.

All of a project's header files should be listed as descendants of the project's source directory without use of UNIX directory aliases `.` (the current directory) or `..` (the parent directory). For example, `google-awesome-project/src/base/logging.h` should be included as:

```cpp
#include "base/logging.h"
```

Headers should only be included using an angle-bracketed path if the library requires you to do so. In particular, the following headers require angle brackets:

- C and C++ standard library headers (e.g., `<stdlib.h>` and `<string>`).
- POSIX, Linux, and Windows system headers (e.g., `<unistd.h>` and `<windows.h>`).
- In rare cases, third_party libraries (e.g., `<Python.h>`).

In `<dir/foo>.cc` or `<dir/foo_test>.cc`, whose main purpose is to implement or test the stuff in `<dir2/foo2>.h`, order your includes as follows:

1. `<dir2/foo2>.h`.
2. A blank line
3. C system headers, and any other headers in angle brackets with the `.h` extension, e.g., `<unistd.h>`, `<stdlib.h>`, `<Python.h>`.
4. A blank line
5. C++ standard library headers (without file extension), e.g., `<algorithm>`, `<cstddef>`.
6. A blank line
7. Other libraries' `.h` files.
8. A blank line.
9. Your project's `.h` files.

Separate each non-empty group with one blank line.

With the preferred ordering, if the related header `<dir2/foo2>.h` omits any necessary includes, the build of `<dir/foo>.cc` or `<dir/foo>_test.cc` will break. Thus, this rule ensures that build breaks show up first for the people working on these files, not for innocent people in other packages.

`<dir/foo>.cc` and `<dir2/foo2>.h` are usually in the same directory (e.g., `base/basictypes_test.cc` and `base/basictypes.h`), but may sometimes be in different directories too .

Note that the C headers such as `stddef.h` are essentially interchangeable with their C++ counterparts (`cstddef`). Either style is acceptable, but prefer consistency with existing code.

Within each section the includes should be ordered alphabetically. Note that older code might not conform to this rule and should be fixed when convenient.

For example, the includes in `google-awesome-project/src/foo/internal/fooserver.cc` might look like this:

```cpp
#include "foo/server/fooserver.h"

#include <sys/types.h>
#include <unistd.h>

#include <string>
#include <vector>

#include "base/basictypes.h"
#include "foo/server/bar.h"
#include "third_party/absl/flags/flag.h"
```

**Exception:**

Sometimes, system-specific code needs conditional includes. Such code can put conditional includes after other includes. Of course, keep your system-specific code small and localized. Example:

```cpp
#include "foo/public/fooserver.h"

#ifdef _WIN32
#include <windows.h>
#endif  // _WIN32
```
