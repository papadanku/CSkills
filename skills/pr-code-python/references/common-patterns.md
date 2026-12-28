# Python Common Patterns

Reusable Python 3 patterns with 4-space indentation, explicit types, and clean error handling.

## Path & File I/O

```python
from pathlib import Path


def read_utf8_text(file_path: Path) -> str:
    """Read and return UTF-8 text from file_path."""
    with file_path.open("r", encoding="utf-8") as handle:
        return handle.read()
```

## Dataclasses for Structured Data

```python
from dataclasses import dataclass, field


@dataclass
class BuildSummary:
    total_files: int
    failed_files: list[str] = field(default_factory=list)

    @property
    def has_failures(self) -> bool:
        return bool(self.failed_files)
```

## Logging Over Bare `print`

```python
import logging

logger = logging.getLogger(__name__)


def load_config(config_path: Path) -> dict[str, object]:
    logger.info("Loading configuration from %s", config_path)
    if not config_path.exists():
        logger.warning("Configuration file missing: %s", config_path)
        return {}
    return {}
```

## CLI Entry Point (`argparse`)

```python
import argparse
import sys


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Process input files.")
    parser.add_argument("input_path", help="Path to input file or directory.")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args(argv)


def main() -> int:
    args = parse_args()
    if args.dry_run:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Explicit Exception Chaining

```python
class ConfigError(RuntimeError):
    """Raised when configuration cannot be parsed."""


def parse_port(raw_value: str) -> int:
    try:
        return int(raw_value)
    except ValueError as error:
        raise ConfigError(f"Invalid port value: {raw_value!r}") from error
```
