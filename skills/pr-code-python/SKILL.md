---
name: pr-code-python
description: Python assistant (PEP 8, 4-space indent) covering Python 3 scripts/CLIs/tests and Project Reality BF2 Python 2.7.18 game logic in mods/pr_repo/python. Use when writing, debugging, or testing Python code.
---

# Python Expert Assistant (`pr-code-python`)

Debug, author, document, refactor, and test Python 3 code using PEP 8 formatting (**4-space indentation**), clear naming, and maintainable structure.

## When to Use

- Writing, refactoring, or reviewing Python 3 scripts, packages, CLIs, or automation workflows.
- Debugging exceptions, subtle mutability/scoping bugs, encoding issues, or performance bottlenecks.
- Writing structured `pytest` or `unittest` tests with clean fixtures and mocks.

## Directory

All reference guides live one level deep in `references/`:

- [The PEP-8 style guide](./references/pep8-style-guide.md): Load when formatting code, grouping imports, or checking line limits, whitespace, and comparisons.
- [The common patterns guide](./references/common-patterns.md): Load when drafting CLIs, file I/O, data classes, context managers, logging, or error handling.
- [The debugging playbook](./references/debugging-playbook.md): Load when diagnosing tracebacks, mutable default arguments, late-binding closures, encoding, or cross-platform path bugs.
- [The unit testing guide](./references/testing-guide.md): Load when writing tests, fixtures, mocks, or parameterized test cases.

## Code Style

- **No code golfing**: Avoid compressed one-liners, deeply nested comprehensions, chained ternaries, or single-line `if`/`for` statements.
- **Indentation & line limits**: Use **4 spaces per indentation level** (never tabs). Target a **79-character** line limit for code (or project-configured formatter limit) (no hard-wrap limit for single-line docstring/comment paragraphs). Wrap long expressions inside parentheses `()`, brackets `[]`, or braces `{}` instead of backslashes.
- **Naming**: Use `PascalCase` for classes, `snake_case` for functions, methods, variables, and modules, and `UPPER_SNAKE_CASE` for module-level constants. Prefer descriptive names (`remaining_retry_count`, `target_file_path`) over single-letter or cryptic abbreviations.
- **Imports**: Place imports at the top of the file on separate lines, grouped as standard library, third-party, and local imports with no wildcard imports (`from module import *`).

## API Documentation (Lean reST / Sphinx)

- **Required standard**: Document public modules, classes, methods, and non-trivial functions using **reStructuredText (reST) / Sphinx-style docstrings** aligned with PEP 257. Skip redundant docstrings on trivial getters/setters or self-explanatory one-line helpers.
- **Delimiter placement & spacing**: Always place opening and closing `"""` on their own lines (even for single-line summaries), and add a **blank line after the closing `"""`** before the code body.
- **Conditional type rules**:
    - **Typed signatures (modern Python 3 with inline type annotations)**: Use `:param <name>:`, `:returns:`, and `:raises <Exception>:`. **Omit** `:type <name>:` and `:rtype:` so types are not duplicated.
    - **Untyped signatures (Python 2.7, legacy code, or unannotated functions)**: Include `:type <name>:` and `:rtype:` alongside `:param <name>:` and `:returns:` (and `:raises <Exception>:` where applicable).
- **Single-line paragraphs**: Keep each paragraph inside docstrings and comment blocks on a single line (no mid-sentence newlines; separate multiple paragraphs with a blank line) to keep git diffs clean.
- **Disallowed formats**: Do **not** use Google-style (`Args:` / `Returns:`), NumPy-style (`Parameters` / `----------`), or inline `#` comments for API documentation. Reserve `#` strictly for non-obvious inline implementation notes.

## Key Patterns & Defaults

- **Target Python 3**: Default to modern Python 3 idioms (`pathlib.Path`, f-strings, type annotations on public signatures, `dataclasses`, `logging` instead of bare `print` in libraries, `with` context managers).
- **Explicit error handling**: Catch specific exceptions (`except ValueError:`), never bare `except:`. Preserve tracebacks with `raise NewError(...) from error`.
- **Truthiness & comparisons**: Use `is None` / `is not None`, avoid `== True` / `== False`, and test empty sequences with `if not items:`.

## Validation

1. Verify **4-space indentation**, clean import grouping, line limits, and `is None` comparisons per [the PEP-8 style guide](./references/pep8-style-guide.md).
2. Check for mutable default arguments, unclosed resources, bare `except:`, and silent error swallowing using [the debugging playbook](./references/debugging-playbook.md).
3. Confirm public modules, classes, methods, and non-trivial functions use lean reST/Sphinx docstrings (standalone `"""` lines + blank line after closing `"""`; omit `:type`/`:rtype:` when annotated, include them when untyped; skip trivial getters/setters and one-liners).
4. Verify edge cases and external boundaries are covered cleanly when writing tests per [the unit testing guide](./references/testing-guide.md).

## Gotchas

- Mutable default arguments (`def add_item(item, items=[]):`) share state across calls; default to `None` and initialize inside the function body.
- Always pass `encoding="utf-8"` explicitly when opening text files so behavior stays consistent across Windows and Linux.
- Check existing repository conventions (such as `pyproject.toml`, `ruff`, `black`, or `pytest` config) before reformatting unrelated code.

## Project Reality: BF2 (Python 2.7.18)

When working in `mods/pr_repo/python` or on BF2 server/game logic (`host`, `bf2`, `_realitycore`), switch to **Python 2.7.18** semantics and load:

- [PR:BF2 PEP-8 style guide](./references/pr-pep8-style-guide.md)
- [PR:BF2 coding standards](./references/pr-coding-standards.md)
- [PR:BF2 architectural patterns](./references/pr-common-patterns.md): Event callbacks, timers, and feature handlers.
- [PR:BF2 debugging & memory safety playbook](./references/pr-debugging-playbook.md): Server hooks and Windows/Linux parity (`rmemory.isWindowsListen`).
- [PR:BF2 unit testing & mocking guide](./references/pr-testing-guide.md): Mocking `host` and `bf2` engine modules.
