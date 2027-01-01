"""The command line: the first argument names the command, and the rest are its own."""

import argparse
from collections.abc import Sequence

from harness.entrypoints import check, install, memory

COMMANDS = {
    "check": (check.main, "check this repository against its own rules"),
    "install": (install.main, "install the profile, the skills and the agents into the work configuration folder"),
    "memory": (memory.main, "list what needs a review in the agents' and the bots' memory"),
}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="scepter.py",
        description="\n".join(f"{name:<8} {summary}" for name, (_, summary) in COMMANDS.items()),
        epilog="scepter.py <command> --help shows the arguments of one.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("arguments", nargs=argparse.REMAINDER)
    chosen = parser.parse_args(argv)
    run, _ = COMMANDS[chosen.command]
    return run(chosen.arguments)
