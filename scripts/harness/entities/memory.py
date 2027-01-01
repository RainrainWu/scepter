"""An agent's memory as the rules look at it."""

from harness.entities.files import Document
from harness.entities.value import Value


class MemoryFolder(Value):
    """agent-memory/<agent>/: its Markdown files, their paths relative to agent-memory/."""

    agent: str
    files: tuple[Document, ...]
