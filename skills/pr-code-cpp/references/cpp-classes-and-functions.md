# C++ Style Guide: Classes and Functions

## Classes

### Implicit Conversions

#### Definition

Neutral Code:

```cpp
class Foo {
  explicit Foo(int x, double y);
  ...
};

void Func(Foo f);
```

Bad Code:

```cpp
Func({42, 3.14});  // Error
```

### Copyable and Movable Types

#### Decision

Good Code:

```cpp
class Copyable {
 public:
  Copyable(const Copyable& other) = default;
  Copyable& operator=(const Copyable& other) = default;

  // The implicit move operations are suppressed by the declarations above.
  // You may explicitly declare move operations to support efficient moves.
};

class MoveOnly {
 public:
  MoveOnly(MoveOnly&& other) = default;
  MoveOnly& operator=(MoveOnly&& other) = default;

  // The copy operations are implicitly deleted, but you can
  // spell that out explicitly if you want:
  MoveOnly(const MoveOnly&) = delete;
  MoveOnly& operator=(const MoveOnly&) = delete;
};

class NotCopyableOrMovable {
 public:
  // Not copyable or movable
  NotCopyableOrMovable(const NotCopyableOrMovable&) = delete;
  NotCopyableOrMovable& operator=(const NotCopyableOrMovable&)
      = delete;

  // The move operations are implicitly disabled, but you can
  // spell that out explicitly if you want:
  NotCopyableOrMovable(NotCopyableOrMovable&&) = delete;
  NotCopyableOrMovable& operator=(NotCopyableOrMovable&&)
      = delete;
};
```

## Functions

### Function Overloading

#### Definition

Neutral Code:

```cpp
/**
 * @brief Provides overloaded text analysis entry points.
 */
class MyClass {
public:
    /**
     * @brief Analyzes a null-terminated or standard string input.
     *
     * @param text Input string to analyze.
     */
    void Analyze(const std::string& text);

    /**
     * @brief Analyzes a raw character buffer of explicit length.
     *
     * @param text Pointer to the start of the character buffer.
     * @param textlen Number of bytes in @p text to process.
     * @note @p text must remain valid for the duration of the call.
     */
    void Analyze(const char* text, size_t textlen);
};
```

### Trailing Return Type Syntax

#### Definition

Neutral Code:

```cpp
int Foo(int x);
```

Neutral Code:

```cpp
auto Foo(int x) -> int;
```
