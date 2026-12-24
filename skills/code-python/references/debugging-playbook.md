# Python Debugging Playbook

Checklist for common Python runtime bugs, scoping traps, and cross-platform issues.

## Mutable Default Arguments

Bad:

```python
def append_tag(tag: str, tags: list[str] = []) -> list[str]:
    tags.append(tag)
    return tags
```

Good:

```python
def append_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    result = [] if tags is None else list(tags)
    result.append(tag)
    return result
```

## Late-Binding Closures in Loops

Callbacks defined inside a loop capture the loop variable by reference, not value. Bind the current value as a default argument:

```python
callbacks = []
for index in range(3):
    callbacks.append(lambda current=index: current)
```

## Mutating a Collection While Iterating

Iterating directly over a list or dict while removing elements skips entries or raises `RuntimeError`. Iterate over a snapshot (`list(items)` or `list(mapping.keys())`) or build a new filtered collection.

## Encoding & Line-Ending Bugs

- Always specify `encoding="utf-8"` for text files; Windows defaults to locale encodings such as `cp1252`.
- Use `newline=""` when opening files for `csv.reader` / `csv.writer` to avoid blank lines on Windows.
- Use `pathlib.Path` rather than manual string concatenation with `/` or `\\`.

## Exception Diagnosis

- Never use bare `except:` — it catches `KeyboardInterrupt` and `SystemExit`.
- When catching `Exception`, log with `logger.exception(...)` so the full traceback is preserved.
- Check for shadowing of built-in names (`list`, `dict`, `id`, `input`, `type`, `file`).
