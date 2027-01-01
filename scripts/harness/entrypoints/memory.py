"""The memory command: parse arguments, wire the adapters into the use case, print findings, set the exit code."""

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from harness.adapters.markdown import MarkdownReader
from harness.adapters.memory import AgentMemory, BotMemory
from harness.entities.policy import MEMORY_FOLDER
from harness.use_cases.memory import MemoryService

AGENTS = "agents"


def main(argv: Sequence[str] | None = None, root: Path | None = None, today: date | None = None) -> int:
    root = root or Path(__file__).resolve().parents[3]
    bots = sorted(soul.parent.name for soul in root.glob("bots/*/SOUL.md"))
    parser = argparse.ArgumentParser(
        prog="scepter.py memory",
        description="Check the format, size and review dates of memory. It changes nothing.",
        epilog="Exits with 0 when nothing needs attention, 1 when something does, 2 when there is no memory to read.",
    )
    parser.add_argument(
        "owners",
        nargs="*",
        metavar="owner",
        help=f"whose memory: {', '.join((AGENTS, *bots))} (default: each one on this machine)",
    )
    parser.add_argument(
        "--work-home",
        type=Path,
        default=Path.home() / ".claude-work",
        help="the work configuration folder, which holds the agents' memory (default: ~/.claude-work)",
    )
    parser.add_argument(
        "--bots-home",
        type=Path,
        default=Path.home() / ".orca/bots",
        help="Orca's folder of bot homes, which hold the bots' memory (default: ~/.orca/bots)",
    )
    arguments = parser.parse_args(argv)

    agents_home = arguments.work_home.expanduser().resolve() / MEMORY_FOLDER
    bots_home = arguments.bots_home.expanduser().resolve()
    homes = {AGENTS: agents_home, **{bot: bots_home / bot for bot in bots}}
    unknown = [owner for owner in arguments.owners if owner not in homes]
    if unknown:
        parser.error(f"unknown owner {', '.join(unknown)}; choose from {', '.join(homes)}")
    chosen = arguments.owners or [owner for owner, home in homes.items() if home.is_dir()] or list(homes)
    missing = [homes[owner] for owner in chosen if not homes[owner].is_dir()]
    for home in missing:
        print(f"error: no folder at {home}", file=sys.stderr)
    if missing:
        return 2

    service = MemoryService(
        AgentMemory(agents_home) if AGENTS in chosen else None,
        BotMemory(bots_home, tuple(bot for bot in bots if bot in chosen)),
        MarkdownReader(),
    )
    result = service.run(today or date.today())
    for finding in result.findings:
        print(f"{finding.path}:{finding.line}: {finding.message}")
    if result.findings:
        print(f"{len(result.findings)} to review.", file=sys.stderr)
        return 1
    print(f"OK: nothing to review, {result.checked} checked.")
    return 0
