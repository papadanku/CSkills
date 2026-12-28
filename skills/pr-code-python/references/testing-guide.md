# Python Unit Testing Guide

Patterns for writing clear, deterministic tests using `pytest` (default) or `unittest`.

## Test Structure (Arrange / Act / Assert)

```python
from pathlib import Path


def test_read_utf8_text_returns_file_contents(tmp_path: Path) -> None:
    sample_file = tmp_path / "sample.txt"
    sample_file.write_text("hello world", encoding="utf-8")

    result = sample_file.read_text(encoding="utf-8")

    assert result == "hello world"
```

## Parameterized Edge Cases

```python
import pytest


@pytest.mark.parametrize(
    ("raw_value", "expected"),
    [
        ("0", 0),
        ("8080", 8080),
    ],
)
def test_parse_valid_port(raw_value: str, expected: int) -> None:
    assert int(raw_value) == expected
```

## Mocking External Boundaries

- Mock network calls, clocks, subprocesses, and external APIs rather than internal helper functions.
- Prefer `monkeypatch` in `pytest` or `unittest.mock.patch` scoped strictly to the target module where the symbol is *looked up*.
- Use `tmp_path` instead of writing temporary files into the repository tree.

## Verification Checklist

- Tests are independent and pass in any execution order.
- Each test checks one behavior with a descriptive name (`test_<unit>_<condition>_<expected>`).
- Both happy-path and error/edge-case paths (empty input, missing file, invalid format) are covered.
