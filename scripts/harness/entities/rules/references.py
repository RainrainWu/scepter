"""Rules for every reference, a skill's or an agent's: its type in its name, and the form that type allows.

A reference is one type: Criteria judges or looks up with a table, Method lists ordered steps, Practice groups
items with their reasons, and Communication says how the output's text reaches its reader. Only a Criteria
reference uses tables and only a Method reference lists ordered steps, so every procedure a skill or agent
follows can be found by name. A reference with two sections or more lists them, and their subsections, in a
table of contents before the first one, so its first lines show its whole outline.
"""

import re
from collections.abc import Iterator

from harness.entities.files import Document
from harness.entities.findings import Finding, error, warning
from harness.entities.policy import BODY_LIMIT, CONTENTS_MINIMUM, REFERENCE_TYPES

REFERENCE_NAME = re.compile(
    "(" + "|".join(reference_type.lower() for reference_type in REFERENCE_TYPES) + r")__[a-z0-9-]+\.md"
)


def contents_line(document: Document) -> str:
    """The table of contents a reference's outline calls for: each section, with its subsections in parentheses."""
    entries = (
        f"{section.name} ({', '.join(section.subsections)})" if section.subsections else section.name
        for section in document.sections
    )
    return "Table of contents: " + ", ".join(entries) + "."


def check_reference(path: str, name: str, document: Document | None) -> Iterator[Finding]:
    """A reference's name is <type>__<topic>.md, its content has the form its type allows, a long one warns,
    and one with several sections lists them in a table of contents."""
    match = REFERENCE_NAME.fullmatch(name)
    if match is None:
        yield error(
            path,
            1,
            "name a reference <type>__<topic>.md, where type is "
            + ", ".join(reference_type.lower() for reference_type in REFERENCE_TYPES),
        )
        return
    if re.search(r"-(guide|template)\.md$", name):
        yield error(path, 1, "name a reference by its topic, without a -guide or -template suffix")
    if document is None:
        yield error(path, 1, "a reference must be UTF-8 text")
        return
    if len(document.body) > BODY_LIMIT:
        yield warning(
            f"{len(document.body)} lines without frontmatter; split it by topic to keep each reference "
            f"within {BODY_LIMIT}",
            path,
        )
    for section in document.sections:
        if any("," in heading for heading in (section.name, *section.subsections)):
            yield error(path, section.line, "a heading holds no comma, which separates the table of contents")
    if len(document.sections) >= CONTENTS_MINIMUM:
        expected = contents_line(document)
        first = document.sections[0].line
        before = [paragraph for paragraph in document.paragraphs if paragraph.line < first]
        if not before or before[-1].text != expected:
            yield error(
                path,
                before[-1].line if before else first,
                f'list the sections right before the first one, as "{expected}"',
            )
    reference_type = match.group(1).capitalize()
    if reference_type == "Criteria" and not document.tables:
        yield error(path, 1, "a Criteria reference judges with a table")
    if reference_type != "Criteria" and document.tables:
        yield error(path, document.tables[0], f"only a Criteria reference uses tables; this one is {reference_type}")
    if reference_type == "Method" and not document.ordered_lists:
        yield error(path, 1, "a Method reference lists ordered steps")
    if reference_type != "Method" and document.ordered_lists:
        yield error(
            path,
            document.ordered_lists[0],
            f"only a Method reference lists ordered steps; this one is {reference_type}",
        )
