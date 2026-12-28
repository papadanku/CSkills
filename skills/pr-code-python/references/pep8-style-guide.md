# PEP-8 Style Guide (Local Reference)

Self-contained reference to Python's PEP-8 conventions with **4-space indentation**.

## 1. Code Layout & Indentation

- **4 spaces per indentation level**: Never use tabs, and never mix tabs and spaces.
- **Continuation lines**: Align vertically inside parentheses, brackets, or braces, or use a 4-space hanging indent distinguishable from the block body:

```python
# Aligned with opening delimiter
result = calculate_total(
    subtotal_amount, tax_rate,
    discount_amount, shipping_cost
)

# Hanging indent (4 extra spaces)
def process_order(
        order_id, customer_email,
        shipping_address, is_express=False):
    pass
```

- **Line length**: Limit code lines to **79 characters** (or the repository's configured formatter limit) and keep each paragraph inside docstrings/comments on a single line (no mid-sentence wrapping; separate multiple paragraphs with a blank line) for cleaner diffs.
- **Line breaks & binary operators**: Break before binary operators so operands and operators align clearly.
- **Blank lines**: Surround top-level functions and classes with **2 blank lines**; surround methods inside a class with **1 blank line**.
- **Encoding**: UTF-8 without BOM.

## 2. Imports

- One import per line at the top of the file.
- Group in order with a blank line between groups:
    1. Standard library imports
    2. Third-party imports
    3. Local application imports
- Avoid wildcard imports (`from module import *`).

## 3. Whitespace

- No extraneous spaces inside `()`, `[]`, or `{}`.
- No spaces before `,`, `;`, or `:`.
- No spaces before `(` in calls or `[` in indexing.
- Single space around binary operators (`=`, `+=`, `==`, `<`, `>`, `!=`, `in`, `not in`, `is`, `is not`, `and`, `or`).
- No spaces around `=` in keyword arguments or default parameter values (`def run(timeout=30):`).
- Strip trailing whitespace on all lines.

## 4. Compound Statements & Readability

- One statement per line (no `;` chaining).
- Put `if`, `for`, and `while` bodies on separate indented lines — never `if value is None: return`.
- Prefer explicit loops and named intermediate variables over deeply nested comprehensions or chained ternaries.

## 5. Comments & Docstrings

- Block comments share the indentation of the following code and begin with `# `.
- Inline comments are separated by at least **2 spaces** and explain *why*, not *what*.
- Use triple double-quotes `"""Summary line."""` for public modules, classes, functions, and methods. Put a blank line after the summary line in multi-line docstrings.

## 6. Programming Recommendations

- Compare to `None` with `is` / `is not`, never `==` / `!=`.
- Do not compare booleans to `True` / `False` with `==` (`if is_ready:`, not `if is_ready == True:`).
- Check empty sequences by truthiness (`if not items:`).
- Catch specific exceptions (`except ValueError:`), never bare `except:`.
- Keep `return` statements consistent (either all paths return a value or none do).
