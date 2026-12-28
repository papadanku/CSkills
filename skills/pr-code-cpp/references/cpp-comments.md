# C++ Style Guide: Comments (Doxygen)

All public and standalone declarations in `.h`/`.hpp` headers and source files must use Doxygen-style comments (`/** ... */` or `///`) with `@brief`, `@param`, `@return`, `@throws`/`@exception`, and `@note` tags. Keep each prose paragraph inside comment blocks on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) for cleaner diffs.

## Struct and Class Comments

Good Code:

```cpp
/**
 * @brief Iterates over the contents of a GargantuanTable.
 *
 * @note Example usage:
 * @code
 * std::unique_ptr<GargantuanTableIterator> iter = table->NewIterator();
 * for (iter->Seek("foo"); !iter->done(); iter->Next()) {
 *     process(iter->key(), iter->value());
 * }
 * @endcode
 */
class GargantuanTableIterator {
    ...
};
```

## Function Comments

#### Function Declarations

Good Code:

```cpp
/**
 * @brief Returns an iterator positioned at the first entry >= start_word.
 *
 * @param start_word Lower-bound key for positioning the iterator.
 * @return Iterator positioned at the matching entry, or nullptr if none exists.
 * @throws std::runtime_error If the underlying table handle is invalid.
 * @note The caller must not use the iterator after the GargantuanTable is destroyed.
 */
std::unique_ptr<Iterator> GetIterator(std::string_view start_word) const;
```

## Variable Comments

#### Class Data Members

Good Code:

```cpp
private:
    /// @brief Used to bounds-check table accesses; -1 means the count is unknown.
    int num_total_entries_;
```

#### Global Variables

Good Code:

```cpp
/// @brief Total number of test cases executed in this regression test.
const int kNumTestCases = 6;
```

## Implementation Comments

#### Function Argument Comments

Bad Code:

```cpp
// What are these arguments?
const DecimalNumber product = CalculateProduct(values, 7, false, nullptr);
```

Good Code:

```cpp
ProductOptions options;
options.set_precision_decimals(7);
options.set_use_cache(ProductOptions::kDontUseCache);
const DecimalNumber product =
    CalculateProduct(values, options, /*completion_callback=*/nullptr);
```

#### Don'ts

Bad Code:

```cpp
// Find the element in the vector.  <-- Bad: obvious!
if (std::find(v.begin(), v.end(), element) != v.end()) {
    Process(element);
}
```

Good Code:

```cpp
// Process "element" unless it was already processed.
if (std::find(v.begin(), v.end(), element) != v.end()) {
    Process(element);
}
```

Good Code:

```cpp
if (!IsAlreadyProcessed(element)) {
    Process(element);
}
```

## TODO Comments

Good Code:

```cpp
// TODO(bug 12345): remove the "Last visitors" feature.
// TODO(example.com/my-design-doc): Manually fix up this code the next time it's touched.
// TODO(user@example.com): Use a "*" here for concatenation operator.
// TODO(username): change this to use relations.
```
