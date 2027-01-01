"""Rules for bots/: each SOUL.md's presence, length and sections, and the references every bot shares."""

import re
from collections.abc import Iterator

from harness.entities.findings import Finding, error
from harness.entities.model import RepositorySnapshot
from harness.entities.policy import SOUL_LIMIT, SOUL_SECTIONS
from harness.entities.rules.references import check_reference
from harness.entities.rules.sections import check_links, folder_files

SHARED = "bots/_shared"
SHARED_LINK = re.compile(rf"\b{SHARED}/(references/[a-z0-9_-]+\.md)\b")


def check_souls(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    for bot in snapshot.bots:
        if bot.soul is None:
            yield error(bot.path, 1, "missing SOUL.md")
            continue
        lines = bot.soul.lines
        if len(lines) >= SOUL_LIMIT:
            yield error(bot.soul.path, SOUL_LIMIT, f"SOUL.md is {len(lines)} lines; keep it under {SOUL_LIMIT}")
        headings = snapshot.document(bot.soul).section_names
        if headings != SOUL_SECTIONS:
            yield error(
                bot.soul.path,
                1,
                f"sections must be {', '.join(SOUL_SECTIONS)} in that order; found {', '.join(headings) or 'none'}",
            )


def check_bot_references(snapshot: RepositorySnapshot) -> Iterator[Finding]:
    """Each shared reference follows its type, and the shared rules name it by its path from the root."""
    for name, file in sorted(snapshot.bot_references.items()):
        yield from check_reference(
            f"{SHARED}/references/{name}", name, None if file is None else snapshot.document(file)
        )
    rules = snapshot.document(snapshot.shared_bot_rules)
    yield from check_links(
        rules,
        SHARED,
        set(SHARED_LINK.findall(rules.file.text)),
        folder_files(snapshot.bot_references, {}),
        lambda file: f"; name it as {SHARED}/{file}",
    )
