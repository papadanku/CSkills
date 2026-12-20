# C++ Style Guide: Other C++ Features - Lambdas, Concepts, and Ranges

## Lambda Expressions

### Definition

Neutral Code:

```cpp
std::sort(v.begin(), v.end(), [](int x, int y) {
  return Weight(x) < Weight(y);
});
```

Neutral Code:

```cpp
int weight = 3;
int sum = 0;
// Captures `weight` by value and `sum` by reference.
std::for_each(v.begin(), v.end(), [weight, &sum](int x) {
  sum += weight * x;
});
```

Neutral Code:

```cpp
const std::vector<int> lookup_table = ...;
std::vector<int> indices = ...;
// Captures `lookup_table` by reference, sorts `indices` by the value
// of the associated element in `lookup_table`.
std::sort(indices.begin(), indices.end(), [&](int a, int b) {
  return lookup_table[a] < lookup_table[b];
});
```

Neutral Code:

```cpp
std::unique_ptr<Foo> foo = ...;
[foo = std::move(foo)] () {
  ...
}
```

Neutral Code:

```cpp
[foo = std::vector<int>({1, 2, 3})] () {
  ...
}
```

### Decision

Bad Code:

```cpp
{
  Foo foo;
  ...
  executor->Schedule([&] { Frobnicate(foo); })
  ...
}
// BAD! The fact that the lambda makes use of a reference to `foo` and
// possibly `this` (if `Frobnicate` is a member function) may not be
// apparent on a cursory inspection. If the lambda is invoked after
// the function returns, that would be bad, because both `foo`
// and the enclosing object could have been destroyed.
```

Good Code:

```cpp
{
  Foo foo;
  ...
  executor->Schedule([&foo] { Frobnicate(foo); })
  ...
}
// BETTER - The compile will fail if `Frobnicate` is a member
// function, and it's clearer that `foo` is dangerously captured by
// reference.
```

## Concepts and Constraints

### Decision

Bad Code:

```cpp
template <typename T>     // Bad - redundant with negligible benefit
concept Addable = std::copyable<T> && requires(T a, T b) { a + b; };
template <Addable T>
T Add(T x, T y, T z) { return x + y + z; }
```

## Range Factories, Adaptors, and Views

### Decision

Bad Code:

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

Good Code:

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
