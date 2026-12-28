"""The install command line: parse arguments, wire the adapters into the install use case, print, set the exit code."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from harness.adapters.criteria import TouchstoneCriteria
from harness.adapters.filesystem import FilesystemRepository
from harness.adapters.work_home import FilesystemLinkFolder, FilesystemWorkHome
from harness.entities.installation import AGENTS
from harness.entities.policy import CRITERIA_FILE
from harness.use_cases.install import InstallService


def main(argv: Sequence[str] | None = None, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install scepter into the work configuration folder.")
    parser.add_argument(
        "--work-home",
        type=Path,
        default=Path.home() / ".claude-work",
        help="the work configuration folder (default: ~/.claude-work)",
    )
    parser.add_argument(
        "--link-into",
        type=Path,
        metavar="FOLDER",
        help="also link each skill and agent into this folder, such as the ~/.claude a cloud session reads",
    )
    arguments = parser.parse_args(argv)

    root = (root or Path(__file__).resolve().parents[3]).resolve()
    # Expanded and resolved, because this exact path is rendered into every agent definition.
    work_home = arguments.work_home.expanduser().resolve()
    link_folder = None if arguments.link_into is None else arguments.link_into.expanduser().resolve()
    service = InstallService(
        FilesystemRepository(root, lambda: ()),
        TouchstoneCriteria(),
        FilesystemWorkHome(work_home),
        str(root),
        None if link_folder is None else FilesystemLinkFolder(link_folder),
    )
    plan = service.run()

    linking = plan.linking
    for message in (*plan.warnings, *(linking.warnings if linking else ())):
        print(f"warning: {message}", file=sys.stderr)
    for message in (*plan.problems, *(linking.problems if linking else ())):
        print(f"error: {message}", file=sys.stderr)
    if not plan.allowed:
        print("Nothing was installed.", file=sys.stderr)
        return 1
    for path in plan.remove_links:
        print(f"{work_home / path} removed, because scepter no longer has it")
    for link in plan.links:
        print(f"{work_home / link.link} -> {link.target}")
    for agent in plan.agents:
        source = f"{root}/agents/{agent.name}/{agent.name}.md"
        print(f"{work_home / AGENTS / agent.name / agent.name}.md rendered from {source}")
        if agent.criteria is not None:
            print(f"{work_home / AGENTS / agent.name / CRITERIA_FILE} written from touchstone")
    print(
        f"Start bot sessions with CLAUDE_CONFIG_DIR={work_home}, so agents, skills and agent memory resolve under it."
    )
    if linking is not None:
        for path in linking.remove:
            print(f"{linking.root}/{path} removed, because scepter no longer has it")
        for link in linking.links:
            print(f"{linking.root}/{link.link} -> {link.target}")
        print(
            f"CLAUDE.md and output-specs.md were not linked into {linking.root}, because the profile's rules would "
            "change how every session there behaves."
        )
    return 0
