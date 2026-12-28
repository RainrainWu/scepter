"""Reads scepter from disk into a RepositorySnapshot."""

from collections.abc import Callable, Iterable, Iterator
from pathlib import Path

from harness.entities.files import FolderFiles, TextFile
from harness.entities.model import AgentFolder, BotFolder, DiagramFolder, RepositorySnapshot, SkillFolder

# Claude Code syncs the account's own skills into this folder; .gitignore keeps it out of the repository.
SYNCED_SKILLS = "synced"


class FilesystemRepository:
    """Implements RepositorySource. tracked_paths lists the files git tracks, for the work-content scan."""

    def __init__(self, root: Path, tracked_paths: Callable[[], Iterable[str]]) -> None:
        self._root = root
        self._tracked_paths = tracked_paths

    def snapshot(self) -> RepositorySnapshot:
        return RepositorySnapshot(
            skills=tuple(self.skill(name) for name in self.folders("skills") if name != SYNCED_SKILLS),
            agents=tuple(self.agent(name) for name in self.folders("agents")),
            bots=tuple(self.bot(name) for name in self.folders("bots")),
            diagrams={name: self.diagrams(name) for name in self.folders("docs/skills")},
            readme=self.text("README.md"),
            claude_md=self.text("CLAUDE.md"),
            shared_agent_rules=self.text("agents/_shared/working-rules.md"),
            top_level_entries=tuple(sorted(entry.name for entry in self._root.iterdir())),
            tracked_text_files=tuple(self.tracked_text_files()),
        )

    def tracked_text_files(self) -> Iterator[TextFile]:
        """Every tracked file that reads as UTF-8 text, whatever its suffix; binary files are skipped."""
        for path in self._tracked_paths():
            if (self._root / path).is_file():
                file = self.decoded(path)
                if file is not None:
                    yield file

    def folders(self, directory: str) -> list[str]:
        folder = self._root / directory
        if not folder.is_dir():
            return []
        return sorted(entry.name for entry in folder.iterdir() if entry.is_dir() and not entry.name.startswith("_"))

    def text(self, relative: str) -> TextFile:
        return TextFile(path=relative, text=(self._root / relative).read_text(encoding="utf-8"))

    def optional_text(self, relative: str) -> TextFile | None:
        return self.text(relative) if (self._root / relative).is_file() else None

    def decoded(self, relative: str) -> TextFile | None:
        try:
            return self.text(relative)
        except UnicodeDecodeError:
            return None

    def files_in(self, relative: str) -> FolderFiles:
        """Every file in a folder by name, so the rules see each one; None for a file that is not UTF-8 text."""
        folder = self._root / relative
        if not folder.is_dir():
            return {}
        return {
            entry.name: self.decoded(f"{relative}/{entry.name}")
            for entry in sorted(folder.iterdir())
            if entry.is_file()
        }

    def skill(self, name: str) -> SkillFolder:
        base = f"skills/{name}"
        return SkillFolder(
            name=name,
            skill_md=self.optional_text(f"{base}/SKILL.md"),
            references=self.files_in(f"{base}/references"),
            assets=self.files_in(f"{base}/assets"),
        )

    def agent(self, name: str) -> AgentFolder:
        base = f"agents/{name}"
        return AgentFolder(
            name=name,
            definition=self.optional_text(f"{base}/{name}.md"),
            references=self.files_in(f"{base}/references"),
            assets=self.files_in(f"{base}/assets"),
        )

    def bot(self, name: str) -> BotFolder:
        base = self._root / "bots" / name
        return BotFolder(
            name=name,
            soul=self.optional_text(f"bots/{name}/SOUL.md"),
            file_names=tuple(sorted(entry.name for entry in base.iterdir() if entry.is_file())),
        )

    def diagrams(self, skill: str) -> DiagramFolder:
        base = f"docs/skills/{skill}"
        folder = self._root / base
        return DiagramFolder(
            skill=skill,
            sources={source.stem: self.text(f"{base}/{source.name}") for source in sorted(folder.glob("*.json"))},
            exports=tuple(sorted(export.stem for export in folder.glob("*.svg"))),
        )
