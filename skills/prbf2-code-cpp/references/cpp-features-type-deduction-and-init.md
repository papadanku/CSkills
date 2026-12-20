# C++ Style Guide: Other C++ Features - Type Deduction, CTAD, and Designated Initializers

## Type Deduction (including auto)

### Definition

Neutral Code:

```cpp
template <typename T>
void f(T t);

f(0);  // Invokes f<int>(0)
```

Neutral Code:

```cpp
// Sort `vec` in decreasing order
std::sort(vec.begin(), vec.end(), []<typename T>(T lhs, T rhs) { return lhs > rhs; });
```

Neutral Code:

```cpp
auto a = 42;  // a is an int
auto& b = a;  // b is an int&
auto c = b;   // c is an int
auto d{42};   // d is an int, not a std::initializer_list<int>
```

Neutral Code:

```cpp
auto f() { return 0; }  // The return type of f is int
```

Neutral Code:

```cpp
// Sort `vec` in decreasing order
std::sort(vec.begin(), vec.end(), [](auto lhs, auto rhs) { return lhs > rhs; });
```

Neutral Code:

```cpp
[x = 42, y = "foo"] { ... }  // x is an int, and y is a const char*
```

Neutral Code:

```cpp
auto [iter, success] = my_map.insert({key, value});
if (!success) {
  iter->second = value;
}
```

### Decision

#### Local variable type deduction

Neutral Code:

```cpp
std::unique_ptr<WidgetWithBellsAndWhistles> widget =
    std::make_unique<WidgetWithBellsAndWhistles>(arg1, arg2);
absl::flat_hash_map<std::string,
                    std::unique_ptr<WidgetWithBellsAndWhistles>>::const_iterator
    it = my_map_.find(key);
std::array<int, 6> numbers = {4, 8, 15, 16, 23, 42};
```

Good Code:

```cpp
auto widget = std::make_unique<WidgetWithBellsAndWhistles>(arg1, arg2);
auto it = my_map_.find(key);
std::array numbers = {4, 8, 15, 16, 23, 42};
```

Good Code:

```cpp
if (auto it = my_map_.find(key); it != my_map_.end()) {
  WidgetWithBellsAndWhistles& widget = *it->second;
  // Do stuff with `widget`
}
```

#### Function parameter type deduction

Bad Code:

```cpp
void F(auto arg) { ... }
```

Good Code:

```cpp
template <typename T>
void F(T arg) { ... }
```

Bad Code:

```cpp
[](auto x) { decltype(x) y; ... }
```

Good Code:

```cpp
[]<typename T>(T x) { T y; ... }
```

#### Structured bindings

Good Code:

```cpp
auto [/*field_name1=*/bound_name1, /*field_name2=*/bound_name2] = ...
```

## Class Template Argument Deduction

### Definition

Neutral Code:

```cpp
std::array a = {1, 2, 3};  // `a` is a std::array<int, 3>
```

Neutral Code:

```cpp
namespace std {
template <class T, class... U>
array(T, U...) -> std::array<T, 1 + sizeof...(U)>;
}
```

## Designated Initializers

### Definition

Neutral Code:

```cpp
struct Point {
  float x = 0.0;
  float y = 0.0;
  float z = 0.0;
};

Point p = {
  .x = 1.0,
  .y = 2.0,
  // z will be 0.0
};
```
