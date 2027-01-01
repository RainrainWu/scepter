"""Rules for agent-memory/<agent>/: its index, the length of its files, and when each section is due for review."""

import re
from collections.abc import Iterator
from datetime import date, timedelta
from posixpath import normpath

from harness.entities.files import Document, Section
from harness.entities.findings import Finding, error
from harness.entities.memory import MemoryFolder
from harness.entities.policy import MEMORY_FILE_LIMIT, MEMORY_INDEX, MEMORY_LIFETIMES

MARKER = re.compile(r"_(?:(?P<kind>\w+), confirmed|Review by) (?P<day>\d{4}-\d{2}-\d{2})\._$")
FORMAT = "_<Kind>, confirmed <YYYY-MM-DD>._"


def check_memory(folder: MemoryFolder, today: date) -> Iterator[Finding]:
    """Every rule on one agent's memory."""
    yield from check_index(folder)
    for document in folder.files:
        yield from check_length(document)
        if document.file.path != f"{folder.agent}/{MEMORY_INDEX}":
            yield from check_review_dates(document, today)


def check_index(folder: MemoryFolder) -> Iterator[Finding]:
    """The index links every file, and only files that exist."""
    path = f"{folder.agent}/{MEMORY_INDEX}"
    index = next((document for document in folder.files if document.file.path == path), None)
    if index is None:
        yield error(path, 1, "missing index")
        return
    present = {document.file.path for document in folder.files} - {path}
    linked = {
        normpath(f"{folder.agent}/{link.text}"): link.line
        for link in index.links
        if link.text.endswith(".md") and "://" not in link.text
    }
    for target in sorted(linked.keys() - present):
        yield error(path, linked[target], f"links {target}, which does not exist")
    for target in sorted(present - linked.keys()):
        yield error(target, 1, f"not in {MEMORY_INDEX}")


def check_length(document: Document) -> Iterator[Finding]:
    length = len(document.file.lines)
    if length > MEMORY_FILE_LIMIT:
        yield error(document.file.path, 1, f"{length} lines; at most {MEMORY_FILE_LIMIT}")


def check_review_dates(document: Document, today: date) -> Iterator[Finding]:
    """Every section, or each of its entries, says when it was confirmed, and none is due."""
    path = document.file.path
    opening = document.sections[0].line if document.sections else len(document.file.lines) + 1
    if any(block.line < opening for block in (*document.paragraphs, *document.items)) or not document.sections:
        yield error(path, 1, "holds content outside a section, so nothing says when it is due")
    for section in document.sections:
        yield from check_section(path, section, today)


def check_section(path: str, section: Section, today: date) -> Iterator[Finding]:
    opening = MARKER.match(section.paragraphs[0].text) if section.paragraphs else None
    entries = [(item.line, MARKER.search(item.text)) for item in section.items]
    if opening:
        yield from check_marker(path, section.line, f'"{section.name}"', opening, today)
    elif not entries or not all(marker for _, marker in entries):
        yield error(path, section.line, f'"{section.name}" neither starts with {FORMAT} nor ends each entry with it')
    for line, marker in entries:
        if marker:
            yield from check_marker(path, line, f'an entry in "{section.name}"', marker, today)


def check_marker(path: str, line: int, subject: str, marker: re.Match[str], today: date) -> Iterator[Finding]:
    kind, written = marker["kind"], marker["day"]
    try:
        day = date.fromisoformat(written)
    except ValueError:
        yield error(path, line, f"{subject}: {written} is not a date")
        return
    if kind is not None and kind not in MEMORY_LIFETIMES:
        yield error(path, line, f"{subject}: {kind} is not one of {', '.join(MEMORY_LIFETIMES)}")
    elif kind is not None and day > today:
        yield error(path, line, f"{subject} was confirmed on {day}, which is still to come")
    else:
        due = day + timedelta(days=MEMORY_LIFETIMES[kind]) if kind else day
        if due <= today:
            yield error(path, line, f"{subject} has been due for review since {due}")
