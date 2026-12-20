# Google C++ Style Guide: Type Deduction, CTAD & Designated Initializers

## Type Deduction (including auto)

Use type deduction only if it makes the code clearer to readers who aren't familiar with the project, or if it makes the code safer. Do not use it merely to avoid the inconvenience of writing an explicit type.

#### Definition

There are several contexts in which C++ allows (or even requires) types to be deduced by the compiler, rather than spelled out explicitly in the code:

- [Function template argument deduction](https://en.cppreference.com/w/cpp/language/template_argument_deduction): A function template can be invoked without explicit template arguments. The compiler deduces those arguments from the types of the function arguments:

    ```cpp
    template <typename T>
    void f(T t);

    f(0);  // Invokes f<int>(0)
    ```

    A lambda expression can also have template parameters, which are deduced in the same way:

    ```cpp
    // Sort `vec` in decreasing order
    std::sort(vec.begin(), vec.end(), []<typename T>(T lhs, T rhs) { return lhs > rhs; });
    ```

- [`auto` variable declarations](https://en.cppreference.com/w/cpp/language/auto): A variable declaration can use the `auto` keyword in place of the type. The compiler deduces the type from the variable's initializer, following the same rules as function template argument deduction with the same initializer (so long as you don't use curly braces instead of parentheses).

    ```cpp
    auto a = 42;  // a is an int
    auto& b = a;  // b is an int&
    auto c = b;   // c is an int
    auto d{42};   // d is an int, not a std::initializer_list<int>
    ```

    `auto` can be qualified with `const`, and can be used as part of a pointer or reference type, and (since C++17) as a non-type template argument. A rare variant of this syntax uses `decltype(auto)` instead of `auto`, in which case the deduced type is the result of applying [`decltype`](https://en.cppreference.com/w/cpp/language/decltype) to the initializer.

- [Function return type deduction](https://en.cppreference.com/w/cpp/language/function#Return_type_deduction): `auto` (and `decltype(auto)`) can also be used in place of a function return type. The compiler deduces the return type from the `return` statements in the function body, following the same rules as for variable declarations:

    ```cpp
    auto f() { return 0; }  // The return type of f is int
    ```

    [Lambda expression](#Lambda_expressions) return types can be deduced in the same way, but this is triggered by omitting the return type, rather than by an explicit `auto`. Confusingly, [trailing return type](#trailing_return) syntax for functions also uses `auto` in the return-type position, but that doesn't rely on type deduction; it's just an alternative syntax for an explicit return type.

- [`auto` parameters](https://en.cppreference.com/w/cpp/language/auto.html): A function or lambda expression can use the `auto` keyword in place of one or more of its parameter types. This causes it to be a function template instead of an ordinary function, with a separate template parameter for each `auto` function parameter:

    ```cpp
    // Sort `vec` in decreasing order
    std::sort(vec.begin(), vec.end(), [](auto lhs, auto rhs) { return lhs > rhs; });
    ```

- [Lambda init captures](https://isocpp.org/wiki/faq/cpp14-language#lambda-captures): Lambda captures can have explicit initializers, which can be used to declare wholly new variables rather than only capturing existing ones:

    ```cpp
    [x = 42, y = "foo"] { ... }  // x is an int, and y is a const char*
    ```

    This syntax doesn't allow the type to be specified; instead, it's deduced using the rules for `auto` variables.

- [Class template argument deduction](https://en.cppreference.com/w/cpp/language/class_template_argument_deduction): See [below](#CTAD).

- [Structured bindings](https://en.cppreference.com/w/cpp/language/structured_binding): When declaring a tuple, struct, or array using `auto`, you can specify names for the individual elements instead of a name for the whole object; these names are called "structured bindings", and the whole declaration is called a "structured binding declaration". This syntax provides no way of specifying the type of either the enclosing object or the individual names:

    ```cpp
    auto [iter, success] = my_map.insert({key, value});
    if (!success) {
      iter->second = value;
    }
    ```

    The `auto` can also be qualified with `const`, `&`, and `&&`, but note that these qualifiers technically apply to the anonymous tuple/struct/array, rather than the individual bindings. The rules that determine the types of the bindings are quite complex; the results tend to be unsurprising, except that the binding types typically won't be references even if the declaration declares a reference (but they will usually behave like references anyway).

(These summaries omit many details and caveats; see the links for further information.)

#### Pros

- C++ type names can be long and cumbersome, especially when they involve templates or namespaces.
- When a C++ type name is repeated within a single declaration or a small code region, the repetition may not be aiding readability.
- It is sometimes safer to let the type be deduced, since that avoids the possibility of unintended copies or type conversions.

#### Cons

C++ code is usually clearer when types are explicit, especially when type deduction would depend on information from distant parts of the code. In expressions like:

```cpp
auto foo = x.add_foo();
auto i = y.Find(key);
```

it may not be obvious what the resulting types are if the type of `y` isn't very well known, or if `y` was declared many lines earlier.

Programmers have to understand when type deduction will or won't produce a reference type, or they'll get copies when they didn't mean to.

If a deduced type is used as part of an interface, then a programmer might change its type while only intending to change its value, leading to a more radical API change than intended.

#### Decision

The fundamental rule is: use type deduction only to make the code clearer or safer, and do not use it merely to avoid the inconvenience of writing an explicit type. When judging whether the code is clearer, keep in mind that your readers are not necessarily on your team, or familiar with your project, so types that you and your reviewer experience as unnecessary clutter will very often provide useful information to others. For example, you can assume that the return type of `make_unique<Foo>()` is obvious, but the return type of `MyWidgetFactory()` probably isn't.

These principles apply to all forms of type deduction, but the details vary, as described in the following sections.

##### Function template argument deduction

Function template argument deduction is almost always OK. Type deduction is the expected default way of interacting with function templates, because it allows function templates to act like infinite sets of ordinary function overloads. Consequently, function templates are almost always designed so that template argument deduction is clear and safe, or doesn't compile.

##### Local variable type deduction

For local variables, you can use type deduction to make the code clearer by eliminating type information that is obvious or irrelevant, so that the reader can focus on the meaningful parts of the code:

```cpp
std::unique_ptr<WidgetWithBellsAndWhistles> widget =
    std::make_unique<WidgetWithBellsAndWhistles>(arg1, arg2);
absl::flat_hash_map<std::string,
                    std::unique_ptr<WidgetWithBellsAndWhistles>>::const_iterator
    it = my_map_.find(key);
std::array<int, 6> numbers = {4, 8, 15, 16, 23, 42};
```

```cpp
auto widget = std::make_unique<WidgetWithBellsAndWhistles>(arg1, arg2);
auto it = my_map_.find(key);
std::array numbers = {4, 8, 15, 16, 23, 42};
```

Types sometimes contain a mixture of useful information and boilerplate, such as `it` in the example above: it's obvious that the type is an iterator, and in many contexts the container type and even the key type aren't relevant, but the type of the values is probably useful. In such situations, it's often possible to define local variables with explicit types that convey the relevant information:

```cpp
if (auto it = my_map_.find(key); it != my_map_.end()) {
  WidgetWithBellsAndWhistles& widget = *it->second;
  // Do stuff with `widget`
}
```

If the type is a template instance, and the parameters are boilerplate but the template itself is informative, you can use class template argument deduction to suppress the boilerplate. However, cases where this actually provides a meaningful benefit are quite rare. Note that class template argument deduction is also subject to a [separate style rule](#CTAD).

Explicit types for elements of `map`-like containers are easy to get wrong. In those cases [structured bindings](#Structured_Bindings) for the key and value are almost always clearer than a single variable representing the pair.

Do not use `decltype(auto)` if a simpler option will work; because it's a fairly obscure feature, it has a high cost in code clarity.

See [TotW #232](https://abseil.io/tips/232) for more details on when to use `auto` for variable declarations.

##### Return type deduction

Use return type deduction (for both functions and lambdas) only if the function body has a very small number of `return` statements, and very little other code, because otherwise the reader may not be able to tell at a glance what the return type is. Furthermore, use it only if the function or lambda has a very narrow scope, because functions with deduced return types don't define abstraction boundaries: the implementation *is* the interface. In particular, public functions in header files should almost never have deduced return types.

##### Function parameter type deduction

Avoid using parameter type deduction (using either `auto` or template parameters) if you can give the parameter a specific type instead. If it will only be called with one type, it will almost always be clearer to make that type explicit, unless it is called very close to where it's defined (so that the reader can easily see both), or it's a lambda being passed to an interface so well-known that it's obvious what type it will eventually be called with (e.g., the `std::sort` example above)

Do not use `auto` parameters in non-lambda functions. Use named template parameters instead, because they are more explicit about the fact that the function is a template:

```cpp
void F(auto arg) { ... }
```

```cpp
template <typename T>
void F(T arg) { ... }
```

In a lambda expression, if you need to refer to the type of a parameter, prefer to make that type a template parameter:

```cpp
[](auto x) { decltype(x) y; ... }
```

```cpp
[]<typename T>(T x) { T y; ... }
```

##### Lambda init captures

Init captures are covered by a [more specific style rule](#Lambda_expressions), which largely supersedes the general rules for type deduction.

##### Structured bindings

Unlike other forms of type deduction, structured bindings can actually give the reader additional information, by giving meaningful names to the elements of a larger object. This means that a structured binding declaration may provide a net readability improvement over an explicit type, even in cases where `auto` would not. Structured bindings are especially beneficial when the object is a pair or tuple (as in the `insert` example above), because they don't have meaningful field names to begin with, but note that you generally [shouldn't use pairs or tuples](#Structs_vs._Tuples) unless a pre-existing API like `insert` forces you to.

The elements of containers like `std::map<K, V>` benefit especially from structured bindings; not only can the two parts of the pair be given more specific names, but the use of type deduction dodges the common bug of failing to `const`-qualify the key type of the element, which often surprisingly succeeds in compiling by introducing unintended copying.

If the object being bound is a struct, it may sometimes be helpful to provide names that are more specific to your usage, but keep in mind that this may also mean the names are less recognizable to your reader than the field names. We recommend using a comment to indicate the name of the underlying field, if it doesn't match the name of the binding, using the same syntax as for function parameter comments:

```cpp
auto [/*field_name1=*/bound_name1, /*field_name2=*/bound_name2] = ...
```

As with function parameter comments, this can enable tools to detect if you get the order of the fields wrong.

## Class Template Argument Deduction

Use class template argument deduction only with templates that have explicitly opted into supporting it.

#### Definition

[Class template argument deduction](https://en.cppreference.com/w/cpp/language/class_template_argument_deduction) (often abbreviated "CTAD") occurs when a variable is declared with a type that names a template, and the template argument list is not provided (not even empty angle brackets):

```cpp
std::array a = {1, 2, 3};  // `a` is a std::array<int, 3>
```

The compiler deduces the arguments from the initializer using the template's "deduction guides", which can be explicit or implicit.

Explicit deduction guides look like function declarations with trailing return types, except that there's no leading `auto`, and the function name is the name of the template. For example, the above example relies on this deduction guide for `std::array`:

```cpp
namespace std {
template <class T, class... U>
array(T, U...) -> std::array<T, 1 + sizeof...(U)>;
}
```

Constructors in a primary template (as opposed to a template specialization) also implicitly define deduction guides.

When you declare a variable that relies on CTAD, the compiler selects a deduction guide using the rules of constructor overload resolution, and that guide's return type becomes the type of the variable.

#### Pros

CTAD can sometimes allow you to omit boilerplate from your code.

#### Cons

The implicit deduction guides that are generated from constructors may have undesirable behavior, or be outright incorrect. This is particularly problematic for constructors written before CTAD was introduced in C++17, because the authors of those constructors had no way of knowing about (much less fixing) any problems that their constructors would cause for CTAD. Furthermore, adding explicit deduction guides to fix those problems might break any existing code that relies on the implicit deduction guides.

CTAD also suffers from many of the same drawbacks as `auto`, because they are both mechanisms for deducing all or part of a variable's type from its initializer. CTAD does give the reader more information than `auto`, but it also doesn't give the reader an obvious cue that information has been omitted.

#### Decision

Do not use CTAD with a given template unless the template's maintainers have opted into supporting use of CTAD by providing at least one explicit deduction guide (all templates in the `std` namespace are also presumed to have opted in). This should be enforced with a compiler warning if available.

Uses of CTAD must also follow the general rules on [Type deduction](#Type_deduction).

## Designated Initializers

Use designated initializers only in their C++20-compliant form.

#### Definition

[Designated initializers](https://en.cppreference.com/w/cpp/language/aggregate_initialization#Designated_initializers) are a syntax that allows for initializing an aggregate ("plain old struct") by naming its fields explicitly:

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

The explicitly listed fields will be initialized as specified, and others will be initialized in the same way they would be in a traditional aggregate initialization expression like `Point{1.0, 2.0}`.

#### Pros

Designated initializers can make for convenient and highly readable aggregate expressions, especially for structs with less straightforward ordering of fields than the `Point` example above.

#### Cons

While designated initializers have long been part of the C standard and supported by C++ compilers as an extension, they were not supported by C++ prior to C++20.

The rules in the C++ standard are stricter than in C and compiler extensions, requiring that the designated initializers appear in the same order as the fields appear in the struct definition. So in the example above, it is legal according to C++20 to initialize `x` and then `z`, but not `y` and then `x`.

#### Decision

Use designated initializers only in the form that is compatible with the C++20 standard: with initializers in the same order as the corresponding fields appear in the struct definition.
