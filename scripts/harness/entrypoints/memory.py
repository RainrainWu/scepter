"""The memory command: parse arguments, wire the adapters into the use case, print findings, set the exit code."""

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from harness.adapters.markdown import MarkdownReader
from harness.adapters.memory import FilesystemMemory
from harness.entities.policy import MEMORY_FOLDER
from harness.use_cases.memory import MemoryService


def main(argv: Sequence[str] | None = None, today: date | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="scepter.py memory",
        description="Check the format, size and review dates of the agents' memory. It changes nothing.",
        epilog="Exits with 0 when nothing needs attention, 1 when something does, 2 when there is no memory to read.",
    )
    parser.add_argument(
        "--work-home",
        type=Path,
        default=Path.home() / ".claude-work",
        help="the work configuration folder (default: ~/.claude-work)",
    )
    arguments = parser.parse_args(argv)

    root = arguments.work_home.expanduser().resolve() / MEMORY_FOLDER
    if not root.is_dir():
        print(f"error: no folder at {root}", file=sys.stderr)
        return 2
    result = MemoryService(FilesystemMemory(root), MarkdownReader()).run(today or date.today())
    for finding in result.findings:
        print(f"{finding.path}:{finding.line}: {finding.message}")
    if result.findings:
        print(f"{len(result.findings)} to review.", file=sys.stderr)
        return 1
    print(f"OK: nothing to review, {result.agents} agents checked.")
    return 0
