# C++ Style Guide: Header Files

## The #define Guard

Good Code:

```cpp
#ifndef FOO_BAR_BAZ_H_
#define FOO_BAR_BAZ_H_

...

#endif  // FOO_BAR_BAZ_H_
```

## Forward Declarations

### Definition

Neutral Code:

```cpp
// In a C++ source file:
class B;
void FuncInB();
extern int variable_in_b;
ABSL_DECLARE_FLAG(flag_in_b);
```

## Defining Functions in Header Files

### Decision

Good Code:

```cpp
/**
 * @brief Example class template demonstrating header vs. out-of-line definitions.
 *
 * @tparam T Element or value type managed by the class.
 */
template <typename T>
class Foo {
public:
    /**
     * @brief Returns the stored bar value.
     *
     * @return Current integer value of bar_.
     */
    int bar() { return bar_; }

    /**
     * @brief Performs complex processing defined out of line.
     *
     * @note Keep large method bodies out of headers to minimize compile times.
     */
    void MethodWithHugeBody();

private:
    /// @brief Cached integer state returned by bar().
    int bar_;
};

// Implementation details only below here

template <typename T>
void Foo<T>::MethodWithHugeBody() {
    ...
}
```

## Names and Order of Includes

Good Code:

```cpp
#include "base/logging.h"
```

Good Code:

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

Good Code:

```cpp
#include "foo/public/fooserver.h"

#ifdef _WIN32
#include <windows.h>
#endif  // _WIN32
```
