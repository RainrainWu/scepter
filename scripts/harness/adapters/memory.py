"""Reads the agents' memory from disk."""

from pathlib import Path

from harness.entities.files import TextFile


class FilesystemMemory:
    """Implements MemorySource on the folder that holds one folder per agent."""

    def __init__(self, root: Path) -> None:
        self._root = root

    def files(self) -> dict[str, tuple[TextFile, ...]]:
        return {
            folder.name: tuple(self.text(path) for path in sorted(folder.rglob("*.md")) if path.is_file())
            for folder in sorted(self._root.iterdir())
            if folder.is_dir() and not folder.name.startswith(".")
        }

    def text(self, path: Path) -> TextFile:
        """One file; bytes that are not UTF-8 are replaced, since the rules read only its structure."""
        return TextFile(
            path=path.relative_to(self._root).as_posix(), text=path.read_text(encoding="utf-8", errors="replace")
        )
