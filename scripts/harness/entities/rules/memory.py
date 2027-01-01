"""Rules for the memory of an agent or a bot: its index, its files' length, and when each section is due for review."""

import re
from collections.abc import Iterator, Mapping
from datetime import date, timedelta
from posixpath import normpath

from harness.entities.files import Document, Section
from harness.entities.findings import Finding, error
from harness.entities.memory import MemoryFolder
from harness.entities.policy import AGENT_MEMORY_LIFETIMES, BOT_MEMORY_LIFETIMES, MEMORY_FILE_LIMIT, MEMORY_INDEX

MARKER = re.compile(r"_(?:(?P<kind>\w+), confirmed|Review by) (?P<day>\d{4}-\d{2}-\d{2})\._$")
FORMAT = "_<Kind>, confirmed <YYYY-MM-DD>._"


def check_memory(folder: MemoryFolder, today: date) -> Iterator[Finding]:
    """Every rule on one memory."""
    lifetimes = BOT_MEMORY_LIFETIMES if folder.is_bot else AGENT_MEMORY_LIFETIMES
    yield from check_index(folder)
    for document in folder.files:
        yield from check_length(document)
        if document.file.path != f"{folder.owner}/{MEMORY_INDEX}":
            yield from check_review_dates(document, lifetimes, today)


def check_index(folder: MemoryFolder) -> Iterator[Finding]:
    """The index links every file, and only files that exist."""
    path = f"{folder.owner}/{MEMORY_INDEX}"
    index = next((document for document in folder.files if document.file.path == path), None)
    if index is None:
        yield error(path, 1, "missing index")
        return
    present = {document.file.path for document in folder.files} - {path}
    linked = {
        normpath(f"{folder.owner}/{link.text}"): link.line
        for link in index.links
        if link.text.endswith(".md") and "://" not in link.text
    }
    for target in sorted(linked.keys() - present):
        yield error(path, linked[target], f"links {target}, which does not exist")
    for target in sorted(present - linked.keys()):
        yield error(target, 1, f"not in {MEMORY_INDEX}")
    if folder.is_bot:
        filed = {link.line for link in index.links if link.text.endswith(".md")}
        for item in index.items:
            if item.line not in filed:
                yield error(path, item.line, "holds a note that no file has taken in yet")


def check_length(document: Document) -> Iterator[Finding]:
    length = len(document.file.lines)
    if length > MEMORY_FILE_LIMIT:
        yield error(document.file.path, 1, f"{length} lines; at most {MEMORY_FILE_LIMIT}")


def check_review_dates(document: Document, lifetimes: Mapping[str, int | None], today: date) -> Iterator[Finding]:
    """Every section, or each of its entries, says when it was confirmed, and none is due."""
    path = document.file.path
    opening = document.sections[0].line if document.sections else len(document.file.lines) + 1
    if any(block.line < opening for block in (*document.paragraphs, *document.items)) or not document.sections:
        yield error(path, 1, "holds content outside a section, so nothing says when it is due")
    for section in document.sections:
        yield from check_section(path, section, lifetimes, today)


def check_section(path: str, section: Section, lifetimes: Mapping[str, int | None], today: date) -> Iterator[Finding]:
    opening = MARKER.match(section.paragraphs[0].text) if section.paragraphs else None
    entries = [(item.line, MARKER.search(item.text)) for item in section.items]
    if opening:
        yield from check_marker(path, section.line, f'"{section.name}"', opening, lifetimes, today)
    elif not entries or not all(marker for _, marker in entries):
        yield error(path, section.line, f'"{section.name}" neither starts with {FORMAT} nor ends each entry with it')
    for line, marker in entries:
        if marker:
            yield from check_marker(path, line, f'an entry in "{section.name}"', marker, lifetimes, today)


def check_marker(
    path: str, line: int, subject: str, marker: re.Match[str], lifetimes: Mapping[str, int | None], today: date
) -> Iterator[Finding]:
    kind, written = marker["kind"], marker["day"]
    try:
        day = date.fromisoformat(written)
    except ValueError:
        yield error(path, line, f"{subject}: {written} is not a date")
        return
    if kind is not None and kind not in lifetimes:
        yield error(path, line, f"{subject}: {kind} is not one of {', '.join(lifetimes)}")
    elif kind is not None and day > today:
        yield error(path, line, f"{subject} was confirmed on {day}, which is still to come")
    else:
        days = lifetimes[kind] if kind else 0
        due = None if days is None else day + timedelta(days=days)
        if due is not None and due <= today:
            yield error(path, line, f"{subject} has been due for review since {due}")
