"""Reads the memory of the agents and the bots from disk."""

from collections.abc import Iterable
from pathlib import Path

from harness.entities.files import TextFile
from harness.entities.policy import BOT_MEMORY_ARCHIVE, MEMORY_INDEX


class AgentMemory:
    """Implements MemorySource on the folder that holds one folder per agent."""

    def __init__(self, root: Path) -> None:
        self._root = root

    def files(self) -> dict[str, tuple[TextFile, ...]]:
        return {
            folder.name: read(self._root, folder.rglob("*.md"))
            for folder in sorted(self._root.iterdir())
            if folder.is_dir() and not folder.name.startswith(".")
        }


class BotMemory:
    """Implements MemorySource on Orca's folder of bot homes, which hold much besides memory."""

    def __init__(self, root: Path, bots: tuple[str, ...]) -> None:
        self._root = root
        self._bots = bots

    def files(self) -> dict[str, tuple[TextFile, ...]]:
        return {bot: read(self._root, self.paths(self._root / bot)) for bot in self._bots}

    def paths(self, home: Path) -> list[Path]:
        """The index and memory/, as deep as Orca looks, without the archive that only Orca keeps."""
        found = [home / MEMORY_INDEX, *home.glob("memory/*.md"), *home.glob("memory/*/*.md")]
        return [path for path in found if path != home / "memory" / BOT_MEMORY_ARCHIVE]


def read(root: Path, paths: Iterable[Path]) -> tuple[TextFile, ...]:
    """Each file that exists; bytes that are not UTF-8 are replaced, since the rules read only the structure."""
    return tuple(
        TextFile(path=path.relative_to(root).as_posix(), text=path.read_text(encoding="utf-8", errors="replace"))
        for path in sorted(paths)
        if path.is_file()
    )
