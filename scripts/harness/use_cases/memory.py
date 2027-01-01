"""The memory use case: read each memory through the ports and run every memory rule on it."""

from datetime import date

from harness.entities.findings import Finding
from harness.entities.memory import MemoryFolder
from harness.entities.rules.memory import check_memory
from harness.entities.value import Value
from harness.use_cases.ports import DocumentReader, MemorySource


class MemoryResult(Value):
    findings: tuple[Finding, ...]
    checked: int


class MemoryService:
    def __init__(self, agents: MemorySource | None, bots: MemorySource | None, documents: DocumentReader) -> None:
        self._agents = agents
        self._bots = bots
        self._documents = documents

    def run(self, today: date) -> MemoryResult:
        folders = [*self.folders(self._agents, is_bot=False), *self.folders(self._bots, is_bot=True)]
        return MemoryResult(
            findings=tuple(finding for folder in folders for finding in check_memory(folder, today)),
            checked=len(folders),
        )

    def folders(self, source: MemorySource | None, *, is_bot: bool) -> list[MemoryFolder]:
        return [
            MemoryFolder(owner=owner, files=tuple(self._documents.document(file) for file in files), is_bot=is_bot)
            for owner, files in (source.files() if source else {}).items()
        ]
