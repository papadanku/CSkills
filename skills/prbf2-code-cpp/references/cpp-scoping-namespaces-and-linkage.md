# C++ Style Guide: Scoping - Namespaces and Internal Linkage

## Namespaces

### Decision

Good Code:

```cpp
// In the .h file
namespace mynamespace {

// All declarations are within the namespace scope.
// Notice the lack of indentation.
class MyClass {
 public:
  ...
  void Foo();
};

}  // namespace mynamespace
```

Good Code:

```cpp
// In the .cc file
namespace mynamespace {

// Definition of functions is within scope of the namespace.
void MyClass::Foo() {
  ...
}

}  // namespace mynamespace
```

Good Code:

```cpp
#include "a.h"

ABSL_FLAG(bool, someflag, false, "a flag");

namespace mynamespace {

using ::foo::Bar;

...code for mynamespace...    // Code goes against the left margin.

}  // namespace mynamespace
```

Bad Code:

```cpp
// Forbidden -- This pollutes the namespace.
using namespace foo;
```

Good Code:

```cpp
// In a .h file, an alias must not be a separate API, or must be hidden in
// an implementation detail.
namespace librarian {

namespace internal {  // Internal, not part of the API.
namespace sidetable = ::pipeline_diagnostics::sidetable;
}

inline void my_inline_function() {
  // Local to a function.
  namespace baz = ::foo::bar::baz;
  ...
}

}  // namespace librarian
```

Good Code:

```cpp
// Remove uninteresting parts of some commonly used names in .cc files.
namespace sidetable = ::pipeline_diagnostics::sidetable;
```

Bad Code:

```cpp
// We shouldn't use this internal name in non-absl code.
using ::absl::container_internal::ImplementationDetail;
```

Good Code:

```cpp
namespace my_project::my_component {

  ...

}  // namespace my_project::my_component
```

## Internal Linkage

### Decision

Good Code:

```cpp
namespace {
...
}  // namespace
```
