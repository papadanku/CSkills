# Python Common Patterns

Reusable Python 3 patterns with 4-space indentation, explicit type annotations, and lean reST/Sphinx docstrings (omitting `:type` and `:rtype:` since annotations already specify types; skipping redundant docstrings on trivial properties).

## Path & File I/O

```python
"""
File I/O utility helpers.
"""

from pathlib import Path


def read_utf8_text(file_path: Path) -> str:
    """
    Read and return UTF-8 text from a file.

    :param file_path: Path to the text file to read.
    :returns: Full decoded contents of the file.
    :raises FileNotFoundError: If ``file_path`` does not exist.
    :raises UnicodeDecodeError: If the file is not valid UTF-8.
    """

    with file_path.open("r", encoding="utf-8") as handle:
        return handle.read()
```

## Dataclasses for Structured Data

```python
"""
Build summary data structures.
"""

from dataclasses import dataclass, field


@dataclass
class BuildSummary:
    """
    Aggregated outcome of a build or validation run.

    :param total_files: Total number of files processed.
    :param failed_files: Relative paths of files that failed validation.
    """

    total_files: int
    failed_files: list[str] = field(default_factory=list)

    @property
    def has_failures(self) -> bool:
        """
        Indicate whether one or more files failed validation.

        :returns: ``True`` if any file failed, ``False`` otherwise.
        """

        return bool(self.failed_files)
```

## Logging Over Bare `print`

```python
"""
Configuration loading utilities.
"""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def load_config(config_path: Path) -> dict[str, object]:
    """
    Load configuration settings from a file path.

    :param config_path: Path to the configuration file.
    :returns: Parsed configuration mapping, or an empty dict if missing.
    """

    logger.info("Loading configuration from %s", config_path)
    if not config_path.exists():
        logger.warning("Configuration file missing: %s", config_path)
        return {}
    return {}
```

## CLI Entry Point (`argparse`)

```python
"""
Command-line entry point for batch file processing.
"""

import argparse
import sys


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """
    Parse command-line arguments.

    :param argv: Optional argument list; defaults to ``sys.argv[1:]``.
    :returns: Parsed argument namespace.
    """

    parser = argparse.ArgumentParser(description="Process input files.")
    parser.add_argument("input_path", help="Path to input file or directory.")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args(argv)


def main() -> int:
    """
    Run the command-line tool.

    :returns: Process exit code (``0`` on success).
    """

    args = parse_args()
    if args.dry_run:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Explicit Exception Chaining

```python
"""
Port parsing helpers with explicit error chaining.
"""


class ConfigError(RuntimeError):
    """
    Raised when configuration cannot be parsed.
    """


def parse_port(raw_value: str) -> int:
    """
    Parse a TCP/UDP port number from text.

    :param raw_value: Raw string representation of the port number.
    :returns: Parsed integer port number.
    :raises ConfigError: If ``raw_value`` cannot be converted to an integer.
    """

    try:
        return int(raw_value)
    except ValueError as error:
        raise ConfigError(f"Invalid port value: {raw_value!r}") from error
```
