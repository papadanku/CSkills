# C++ Style Guide: Other C++ Features - Memory, RTTI, Portability, Macros, and sizeof

## Ownership and Smart Pointers

### Decision

Good Code:

```cpp
std::unique_ptr<Foo> FooFactory();
void FooConsumer(std::unique_ptr<Foo> ptr);
```

## Run-Time Type Information (RTTI)

### Decision

Bad Code:

```cpp
if (typeid(*data) == typeid(D1)) {
  ...
} else if (typeid(*data) == typeid(D2)) {
  ...
} else if (typeid(*data) == typeid(D3)) {
...
```

## Architecture Portability

Good Code:

```cpp
int64_t my_value{0x123456789};
uint64_t my_mask{uint64_t{3} << 48};
```

## Preprocessor Macros

Bad Code:

```cpp
class WOMBAT_TYPE(Foo) {
  // ...

 public:
  EXPAND_PUBLIC_WOMBAT_API(Foo)

  EXPAND_WOMBAT_COMPARISONS(Foo, ==, <)
};
```

## sizeof

Good Code:

```cpp
MyStruct data;
memset(&data, 0, sizeof(data));
```

Bad Code:

```cpp
memset(&data, 0, sizeof(MyStruct));
```

Good Code:

```cpp
if (raw_size < sizeof(int)) {
  LOG(ERROR) << "compressed record not big enough for count: " << raw_size;
  return false;
}
```
