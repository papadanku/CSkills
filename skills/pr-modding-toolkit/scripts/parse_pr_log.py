#!/usr/bin/env python3
"""
Parse PR:BF2 Debugger, script, and Python 2.7 logs for CTD root causes.

Supports ``mods/pr/logs``, ``mods/pr_repo/Logs``, ``RealityScript.log``,
and ``settings/python_errors_vRepo.log``. Outputs plain text or JSON.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import sys


TEXCOORD_NOISE_PATTERN = re.compile(
    r"tex(?:ture)?\s*coord|uv\s+out\s+of\s+range",
    re.IGNORECASE,
)
SEVERITY_PATTERN = re.compile(
    r"\b(Assert|Error|Fatal|Traceback|Exception|Warning)\b",
    re.IGNORECASE,
)

SEVERITY_LEVELS = (
    "FATAL",
    "ASSERT",
    "ERROR",
    "TRACEBACK",
    "EXCEPTION",
    "WARNING",
)
ACTIONABLE_SEVERITIES = {
    "ERROR",
    "ASSERT",
    "FATAL",
    "TRACEBACK",
    "EXCEPTION",
}

DIAGNOSTIC_HINT_RULES: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"collision|col\d|collisionmesh", re.IGNORECASE),
        "Check CollisionManager.createTemplate, "
        "ObjectTemplate.collisionMesh/setCollisionMesh, and col0-col3.",
    ),
    (
        re.compile(
            r"template.*not found|unknown template|addtemplate",
            re.IGNORECASE,
        ),
        "Verify load order and ObjectTemplate.create / "
        "ObjectTemplate.activeSafe <Class> <Name> context.",
    ),
    (
        re.compile(r"duplicate.*object|duplicate.*template", re.IGNORECASE),
        "Check prbuild_output/FindDuplicateObjects-Core.txt and "
        "FindDuplicateObjects-Levels.txt for collisions.",
    ),
    (
        re.compile(r"networkable|ghost", re.IGNORECASE),
        "Ensure ObjectTemplate.setNetworkableInfo is set on networked parts.",
    ),
    (
        re.compile(
            r"aidll|strategic|aitemplate|weapontemplate",
            re.IGNORECASE,
        ),
        "Check ObjectTemplate.aiTemplate links and remove broken legacy "
        "BF1942 SAI conditionals.",
    ),
    (
        re.compile(r"lightmap|material", re.IGNORECASE),
        "Verify GeometryTemplate.doNotGenerateLightmaps and mapMaterial "
        "indices against materialmanagerdefine.con.",
    ),
    (
        re.compile(r"hud|guiindex|atlas", re.IGNORECASE),
        "Check VehicleHud/WeaponHud.guiIndex against "
        "hudBuilder.setNodeLogicShowVariable and atlaslist.con.",
    ),
    (
        re.compile(r"renddx9|direct3d|d3d9|shader", re.IGNORECASE),
        "On Intel Core/Arc GPUs, force prbf2.exe to the discrete GPU or "
        "update Intel Xe/Arc drivers; check shader parity.",
    ),
    (
        re.compile(r"memory\.dll|out of memory", re.IGNORECASE),
        "Long-session memory.dll crashes may be mitigated with DXVK and "
        "d3d9.deviceLossOnFocusLoss = True.",
    ),
    (
        re.compile(
            r"traceback|importerror|syntaxerror|attributeerror|nameerror",
            re.IGNORECASE,
        ),
        "Server Python uses Python 2.7; avoid f-strings, type annotations, "
        "and Python 3-only APIs in mods/pr_repo/python/.",
    ),
    (
        re.compile(r"not found|cannot open|failed to load", re.IGNORECASE),
        "Verify relative mesh, sound (.ssc/.ogg), animation (.ske/.baf), "
        "or _bf2 ../<orig>/ paths.",
    ),
]


@dataclass
class LogFinding:
    """
    Represents a parsed error, assert, fatal, traceback, or warning line.
    """

    file: str
    line: int
    severity: str
    text: str
    hint: str | None = None


def infer_diagnostic_hint(log_text: str) -> str | None:
    """
    Return a troubleshooting hint if a log line matches a known rule.

    :param log_text: Raw stripped line from a PR:BF2 log file.
    :returns: Hint string for the first matching rule, or ``None``.
    """

    for pattern, hint_message in DIAGNOSTIC_HINT_RULES:
        if pattern.search(log_text) is not None:
            return hint_message
    return None


def collect_log_files(target_path: Path) -> list[Path]:
    """
    Collect readable ``.log`` and ``.txt`` files from a file or directory.

    :param target_path: Path to a single log file or a log directory.
    :returns: Sorted list of candidate log file paths.
    """

    if target_path.is_file():
        return [target_path]

    collected_logs: list[Path] = []
    if target_path.is_dir():
        for candidate_path in sorted(target_path.rglob("*")):
            if (
                candidate_path.is_file()
                and candidate_path.suffix.lower() in {".log", ".txt"}
            ):
                collected_logs.append(candidate_path)
    return collected_logs


def parse_log_file(
    log_path: Path,
    include_texcoord_warnings: bool,
    min_severity: str | None,
) -> list[LogFinding]:
    """
    Extract diagnostic lines from a single PR:BF2 log file.

    :param log_path: Path to the log file to scan.
    :param include_texcoord_warnings: Include noisy UV/texcoord warnings.
    :param min_severity: Optional severity filter (``ERROR`` or ``ALL``).
    :returns: List of extracted ``LogFinding`` entries in file order.
    """

    findings: list[LogFinding] = []
    try:
        file_lines = log_path.read_text(
            encoding="utf-8",
            errors="replace",
        ).splitlines()
    except OSError as os_error:
        return [
            LogFinding(
                file=str(log_path),
                line=0,
                severity="ERROR",
                text=f"Cannot read log file: {os_error}",
                hint=(
                    "Verify file permissions and that the file is not locked."
                ),
            )
        ]

    for line_number, raw_line in enumerate(file_lines, start=1):
        stripped_line = raw_line.strip()
        if not stripped_line:
            continue

        if (
            not include_texcoord_warnings
            and TEXCOORD_NOISE_PATTERN.search(stripped_line) is not None
        ):
            continue

        severity_match = SEVERITY_PATTERN.search(stripped_line)
        if severity_match is None:
            continue

        severity_label = severity_match.group(1).upper()
        if min_severity == "ACTIONABLE":
            if severity_label not in ACTIONABLE_SEVERITIES:
                continue

        hint_message: str | None = None
        if severity_label in ACTIONABLE_SEVERITIES:
            hint_message = infer_diagnostic_hint(stripped_line)

        findings.append(
            LogFinding(
                file=str(log_path),
                line=line_number,
                severity=severity_label,
                text=stripped_line,
                hint=hint_message,
            )
        )

    return findings


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments for the PR:BF2 log parser.

    :returns: Parsed ``argparse.Namespace`` containing CLI options.
    """

    parser = argparse.ArgumentParser(
        description=(
            "Parse PR:BF2 Debugger, script, and Python 2.7 logs to surface "
            "early root causes before a crash."
        )
    )
    parser.add_argument(
        "log_path",
        type=Path,
        help=(
            "Log file or directory (for example mods/pr/logs, "
            "mods/pr_repo/Logs, RealityScript.log, or "
            "settings/python_errors_vRepo.log)."
        ),
    )
    parser.add_argument(
        "--include-texcoord",
        action="store_true",
        help="Include benign texture-coordinate warnings.",
    )
    parser.add_argument(
        "--actionable-only",
        action="store_true",
        help="Show only Error, Assert, Fatal, Traceback, and Exception lines.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=100,
        help="Maximum number of findings to emit (default: 100).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON output for agent consumption.",
    )
    return parser.parse_args()


def main() -> int:
    """
    Run the PR:BF2 log parser CLI.

    :returns: Exit code ``0`` when clean, ``1`` on actionable errors, ``2`` on bad input.
    """

    arguments = parse_arguments()
    if arguments.limit < 1:
        print("Error: --limit must be at least 1.", file=sys.stderr)
        return 2

    log_files = collect_log_files(arguments.log_path)
    if not log_files:
        print(
            f"Error: no log files found at: {arguments.log_path}",
            file=sys.stderr,
        )
        return 2

    min_severity = "ACTIONABLE" if arguments.actionable_only else None
    all_findings: list[LogFinding] = []
    for log_file in log_files:
        file_findings = parse_log_file(
            log_path=log_file,
            include_texcoord_warnings=arguments.include_texcoord,
            min_severity=min_severity,
        )
        all_findings.extend(file_findings)

    total_findings = len(all_findings)
    displayed_findings = all_findings[: arguments.limit]
    has_actionable = any(
        finding.severity in ACTIONABLE_SEVERITIES
        for finding in all_findings
    )

    if arguments.json:
        payload = {
            "files_scanned": len(log_files),
            "total_findings": total_findings,
            "truncated": total_findings > len(displayed_findings),
            "findings": [asdict(finding) for finding in displayed_findings],
        }
        print(json.dumps(payload, indent=2))
        return 1 if has_actionable else 0

    if not all_findings:
        print(
            "OK: no Error/Assert/Warning lines found across "
            f"{len(log_files)} log file(s)."
        )
        return 0

    for finding in displayed_findings:
        print(
            f"[{finding.severity}] {finding.file}:{finding.line}: "
            f"{finding.text}"
        )
        if finding.hint is not None:
            print(f"    Hint: {finding.hint}")

    if total_findings > len(displayed_findings):
        print(
            f"\nTruncated: showing {len(displayed_findings)} of "
            f"{total_findings} finding(s). Re-run with --limit to see more."
        )

    return 1 if has_actionable else 0


if __name__ == "__main__":
    sys.exit(main())
