"""The memory use case: read each agent's memory through the ports and run every memory rule on it."""

from datetime import date

from harness.entities.findings import Finding
from harness.entities.memory import MemoryFolder
from harness.entities.rules.memory import check_memory
from harness.entities.value import Value
from harness.use_cases.ports import DocumentReader, MemorySource


class MemoryResult(Value):
    findings: tuple[Finding, ...]
    agents: int


class MemoryService:
    def __init__(self, memory: MemorySource, documents: DocumentReader) -> None:
        self._memory = memory
        self._documents = documents

    def run(self, today: date) -> MemoryResult:
        folders = [
            MemoryFolder(agent=agent, files=tuple(self._documents.document(file) for file in files))
            for agent, files in self._memory.files().items()
        ]
        return MemoryResult(
            findings=tuple(finding for folder in folders for finding in check_memory(folder, today)),
            agents=len(folders),
        )
