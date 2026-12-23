"""Markdown wraps at a fixed width, except where a line cannot be broken."""

import re
from collections.abc import Iterator

from harness.entities.findings import Finding, error
from harness.entities.model import RepositorySnapshot
from harness.entities.policy import LINE_LIMIT

# What a break must not split: a code span, a link's destination, or a bare address.
UNBREAKABLE = re.compile(r"(`+).*?\1|\]\([^)]*\)|<[^>\s]+>|https?://\S+")
# A line's indentation and list marker, after which the first break can fall.
LEAD = re.compile(r"\s*(?:(?:[-*+]|\d+[.)])\s+)?")


def check_line_length(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for file in snapshot.markdown_files():
        document = snapshot.document(file)
        verbatim = set(document.verbatim)
        for number, line in enumerate(file.lines, 1):
            if number <= document.body_start or number in verbatim or len(line) <= LINE_LIMIT:
                continue
            if breakable(line):
                yield error(file.path, number, f"line is {len(line)} characters; wrap it at {LINE_LIMIT}")


def breakable(line: str) -> bool:
    """Whether a space at or before the limit, after the lead and outside an unbreakable span, can end the line."""
    protected = [match.span() for match in UNBREAKABLE.finditer(line)]
    lead = LEAD.match(line)
    start = lead.end() if lead else 0
    return any(
        line[index] == " " and not any(begin <= index < end for begin, end in protected)
        for index in range(start, min(len(line), LINE_LIMIT + 1))
    )
