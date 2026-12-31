#!/usr/bin/env python3
"""
Search PR:BF2 property, AI, console, and token reference catalogs.

Scans markdown files one level deep inside ``references/`` for matching
entries and returns human-readable lines or structured JSON for agents.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import sys


SKILL_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = SKILL_ROOT / "references"

CATEGORY_TARGETS: dict[str, list[tuple[Path, str]]] = {
    "all": [
        (REFERENCES_DIR, "*.md"),
    ],
    "ai": [
        (REFERENCES_DIR, "ai-*.md"),
        (REFERENCES_DIR, "guide-tokens-ai-*.md"),
    ],
    "objecttemplate": [
        (REFERENCES_DIR, "object-properties-*.md"),
    ],
    "console": [
        (REFERENCES_DIR, "console-*.md"),
    ],
    "vars": [
        (REFERENCES_DIR, "console-vars-*.md"),
    ],
    "tokens": [
        (REFERENCES_DIR, "guide-tokens-*.md"),
    ],
}

HEADING_PREFIX_PAREN_RE = re.compile(r"\(([A-Za-z0-9_]+)\.\*\)\s*$")
HEADING_PREFIX_BARE_RE = re.compile(r"^#{1,2}\s+([A-Za-z0-9_]+)\.\*\s*$")


@dataclass
class PropertyMatch:
    """
    Represents a matching property, command, or token reference entry.
    """

    file: str
    line: int
    entry: str
    details: list[str]


def collect_target_markdown_files(category: str) -> list[Path]:
    """
    Return sorted, deduplicated markdown files for the chosen category.

    :param category: Key from ``CATEGORY_TARGETS`` selecting reference globs.
    :returns: Deduplicated list of existing markdown file paths.
    """

    seen_paths: set[Path] = set()
    markdown_files: list[Path] = []

    for base_directory, glob_pattern in CATEGORY_TARGETS[category]:
        if not base_directory.is_dir():
            continue
        for candidate_path in sorted(base_directory.glob(glob_pattern)):
            if candidate_path.is_file() and candidate_path not in seen_paths:
                seen_paths.add(candidate_path)
                markdown_files.append(candidate_path)

    return markdown_files


def extract_heading_prefix(heading_line: str) -> str:
    """
    Extract a factored namespace prefix from a markdown heading line.

    :param heading_line: Stripped heading text such as ``## renderer.*``.
    :returns: Namespace prefix without trailing ``.*``, or an empty string.
    """

    paren_match = HEADING_PREFIX_PAREN_RE.search(heading_line)
    if paren_match is not None:
        return paren_match.group(1)

    bare_match = HEADING_PREFIX_BARE_RE.match(heading_line)
    if bare_match is not None:
        return bare_match.group(1)

    return ""


def qualify_entry(entry_text: str, active_prefix: str) -> str:
    """
    Prepend an active heading prefix to a backtick-wrapped entry.

    :param entry_text: Bullet entry text beginning after ``- ``.
    :param active_prefix: Namespace prefix inferred from enclosing headings.
    :returns: Qualified entry text preserving the original if prefixed.
    """

    if not active_prefix or not entry_text.startswith("`"):
        return entry_text

    inner_text = entry_text[1:]
    if inner_text.lower().startswith(f"{active_prefix.lower()}."):
        return entry_text

    return f"`{active_prefix}.{inner_text}"


def collect_detail_lines(
    file_lines: list[str],
    start_index: int,
) -> tuple[list[str], int]:
    """
    Read indented detail lines following a bulleted reference entry.

    :param file_lines: All lines of the markdown reference file.
    :param start_index: Index immediately after the matching bullet line.
    :returns: Tuple of collected non-empty detail lines and next line index.
    """

    detail_lines: list[str] = []
    detail_index = start_index

    while detail_index < len(file_lines):
        next_line = file_lines[detail_index]
        if next_line.startswith("    ") or not next_line.strip():
            stripped_detail = next_line.strip()
            if stripped_detail:
                detail_lines.append(stripped_detail)
            detail_index += 1
        else:
            break

    return detail_lines, detail_index


def search_properties(
    query: str,
    category: str,
    result_limit: int,
) -> list[PropertyMatch]:
    """
    Search markdown reference files for entries matching a query substring.

    :param query: Case-insensitive keyword or property prefix to search.
    :param category: Category key restricting which files are scanned.
    :param result_limit: Maximum number of matches to return.
    :returns: Ordered list of matching ``PropertyMatch`` records.
    """

    normalized_query = query.lower()
    matches: list[PropertyMatch] = []
    markdown_files = collect_target_markdown_files(category)

    for markdown_path in markdown_files:
        try:
            file_lines = markdown_path.read_text(
                encoding="utf-8",
                errors="replace",
            ).splitlines()
        except OSError:
            continue

        relative_path = str(markdown_path.relative_to(SKILL_ROOT))
        line_index = 0
        h1_prefix = ""
        h2_prefix = ""

        while line_index < len(file_lines):
            stripped_line = file_lines[line_index].strip()

            if stripped_line.startswith("# "):
                h1_prefix = extract_heading_prefix(stripped_line)
                h2_prefix = ""
                line_index += 1
                continue

            if stripped_line.startswith("## "):
                h2_prefix = extract_heading_prefix(stripped_line)
                line_index += 1
                continue

            if stripped_line.startswith("- `"):
                raw_entry = stripped_line[2:].strip()
                active_prefix = h2_prefix or h1_prefix
                entry_text = qualify_entry(raw_entry, active_prefix)
                if (
                    normalized_query in entry_text.lower()
                    or normalized_query in stripped_line.lower()
                ):
                    detail_lines, next_index = collect_detail_lines(
                        file_lines=file_lines,
                        start_index=line_index + 1,
                    )
                    matches.append(
                        PropertyMatch(
                            file=relative_path,
                            line=line_index + 1,
                            entry=entry_text,
                            details=detail_lines,
                        )
                    )
                    if len(matches) >= result_limit:
                        return matches
                    line_index = next_index
                    continue

            if (
                "`" in stripped_line
                and normalized_query in stripped_line.lower()
                and not stripped_line.startswith("#")
            ):
                matches.append(
                    PropertyMatch(
                        file=relative_path,
                        line=line_index + 1,
                        entry=stripped_line,
                        details=[],
                    )
                )
                if len(matches) >= result_limit:
                    return matches

            line_index += 1

    return matches


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments for the PR:BF2 property lookup tool.

    :returns: Parsed ``argparse.Namespace`` containing CLI options.
    """

    parser = argparse.ArgumentParser(
        description=(
            "Search PR:BF2 properties, console commands, and tokens across "
            "references/."
        )
    )
    parser.add_argument(
        "query",
        help=(
            "Property prefix or keyword (for example magSize, guiIndex, "
            "or aistrategy)."
        ),
    )
    parser.add_argument(
        "--category",
        choices=sorted(CATEGORY_TARGETS.keys()),
        default="all",
        help="Restrict search to a reference category.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help="Maximum number of matches to return (must be >= 1).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON output for agent consumption.",
    )
    return parser.parse_args()


def main() -> int:
    """
    Run the PR:BF2 reference lookup CLI.

    :returns: Exit code ``0`` on success or ``2`` on invalid input/paths.
    """

    arguments = parse_arguments()

    if arguments.limit < 1:
        print("Error: --limit must be at least 1.", file=sys.stderr)
        return 2

    if not REFERENCES_DIR.is_dir():
        print(
            f"Error: references directory not found: {REFERENCES_DIR}",
            file=sys.stderr,
        )
        return 2

    search_results = search_properties(
        query=arguments.query,
        category=arguments.category,
        result_limit=arguments.limit,
    )

    if arguments.json:
        serialized_results = [asdict(match) for match in search_results]
        print(json.dumps(serialized_results, indent=2))
        return 0

    if not search_results:
        print(
            f"No matches found for `{arguments.query}` in category "
            f"`{arguments.category}`."
        )
        return 0

    for match in search_results:
        print(f"{match.file}:{match.line}: {match.entry}")
        for detail_line in match.details:
            print(f"    {detail_line}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
