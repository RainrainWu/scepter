"""Paths under ~/.claude-work are written as the home placeholder, which only the installer renders."""

import re
from collections.abc import Iterator

from harness.entities.findings import Finding, error
from harness.entities.model import RepositorySnapshot
from harness.entities.policy import HOME_PLACEHOLDER

# Used as written, never rendered: the installer links skills, the profile, agent references and assets, and
# bots pull their own files from the repository.
UNRENDERED_PATH = re.compile(r"^(skills|bots|profile)/|^agents/[^/]+/(references|assets)/")
WORK_HOME_NAME = re.compile(r"\.claude-work(?![\w-])")
# An absolute path into ~/.claude-work, so one that names a home folder; ~/ and ${HOME}/ forms do not match.
HOME_FOLDER_WORK_PATH = re.compile(r"(?<![\w~$}.])/(?:[^/\n]+/)+?\.claude-work(?![\w-])")
PLACEHOLDER = re.compile(r"\{\{[A-Za-z_]+\}\}")

Line = tuple[str, int, str]


# Messages never repeat the matched path: it can hold a home folder name, which must stay out of logs.
def check_work_home_paths(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    yield from check_agent_definitions_write_no_literal_work_home(snapshot)
    yield from check_agent_definitions_use_only_the_home_placeholder(snapshot)
    yield from check_unrendered_files_lack_the_placeholder(snapshot)
    yield from check_unrendered_files_name_no_home_folder(snapshot)


def check_agent_definitions_write_no_literal_work_home(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for path, number, line in rendered_lines(snapshot):
        if WORK_HOME_NAME.search(line):
            yield error(path, number, f"writes a path under ~/.claude-work literally; write it as {HOME_PLACEHOLDER}")


def check_agent_definitions_use_only_the_home_placeholder(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for path, number, line in rendered_lines(snapshot):
        for placeholder in PLACEHOLDER.findall(line):
            if placeholder != HOME_PLACEHOLDER:
                yield error(
                    path, number, f"uses {placeholder}; scripts/scepter.py install renders only {HOME_PLACEHOLDER}"
                )


def check_unrendered_files_lack_the_placeholder(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for path, number, line in unrendered_lines(snapshot):
        if HOME_PLACEHOLDER in line:
            yield error(
                path,
                number,
                f"uses {HOME_PLACEHOLDER}, which scripts/scepter.py install renders only in agent definitions",
            )


def check_unrendered_files_name_no_home_folder(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for path, number, line in unrendered_lines(snapshot):
        if HOME_FOLDER_WORK_PATH.search(line):
            yield error(
                path, number, "names a home folder; name the file instead, such as the work profile's CLAUDE.md"
            )


def rendered_lines(snapshot: RepositorySnapshot) -> Iterator[Line]:
    for file in (*(agent.definition for agent in snapshot.agents), snapshot.shared_agent_rules):
        if file is not None:
            for number, line in enumerate(file.lines, 1):
                yield file.path, number, line


def unrendered_lines(snapshot: RepositorySnapshot) -> Iterator[Line]:
    for file in snapshot.tracked_text_files:
        if UNRENDERED_PATH.match(file.path):
            for number, line in enumerate(file.lines, 1):
                yield file.path, number, line
