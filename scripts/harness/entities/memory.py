"""The memory of an agent or a bot as the rules look at it."""

from harness.entities.files import Document
from harness.entities.value import Value


class MemoryFolder(Value):
    """One owner's Markdown files, their paths starting with its name."""

    owner: str
    files: tuple[Document, ...]
    is_bot: bool = False
