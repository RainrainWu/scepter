"""Reads and writes the folders an install touches: the work configuration folder, and one that links into it."""

import json
import os
import shutil
import tempfile
from collections.abc import Sequence
from pathlib import Path

from harness.entities.installation import (
    AGENTS,
    Entry,
    Folder,
    InstallPlan,
    LinkFolderState,
    LinkPlan,
    Missing,
    RegularFile,
    Symlink,
    WorkHomeState,
)

# The agents folder holds this file when an install created it, listing the agents it put there.
MARKER = ".managed-by-install"
# The shell installer's marker: an install it made is still recognized, and the next install replaces it.
LEGACY_MARKER = ".managed-by-install-sh"
# A folder an install linked into holds this file: a JSON object of each link and the target it wrote.
LINK_RECORD = ".linked-by-scepter-install.json"


class FilesystemWorkHome:
    """Implements WorkHomeTarget on a folder on disk."""

    def __init__(self, root: Path) -> None:
        self._root = root

    def inspect(self, paths: Sequence[str], targets: Sequence[str]) -> WorkHomeState:
        marker = self._marker()
        return WorkHomeState(
            root=str(self._root),
            entries={path: _entry(self._root / path) for path in paths},
            agents_managed=marker is not None,
            managed_agents=()
            if marker is None
            else tuple(line for line in marker.read_text(encoding="utf-8").splitlines() if line),
            missing_targets=tuple(target for target in targets if not Path(target).exists()),
        )

    def apply(self, plan: InstallPlan) -> None:
        self._root.mkdir(parents=True, exist_ok=True)
        for link in plan.links:
            _replace_symlink(self._root / link.link, link.target)
        # Everything is rendered before the installed agents are touched, so a failed render leaves them as they were.
        staging = Path(tempfile.mkdtemp(prefix=".agents-staging.", dir=self._root))
        try:
            for agent in plan.agents:
                folder = staging / agent.name
                folder.mkdir()
                (folder / f"{agent.name}.md").write_text(agent.definition, encoding="utf-8")
                for link in agent.folders:
                    (folder / link.link).symlink_to(link.target, target_is_directory=True)
            agents = self._root / AGENTS
            if plan.replace_agents_symlink:
                agents.unlink()
            agents.mkdir(exist_ok=True)
            for name in plan.remove_agents:
                _remove(agents / name)
            marker = agents / MARKER
            marker.write_text("", encoding="utf-8")
            (agents / LEGACY_MARKER).unlink(missing_ok=True)
            for agent in plan.agents:
                (staging / agent.name).rename(agents / agent.name)
                with marker.open("a", encoding="utf-8") as names:
                    names.write(f"{agent.name}\n")
        finally:
            shutil.rmtree(staging, ignore_errors=True)

    def _marker(self) -> Path | None:
        """An earlier install's marker, when the agents folder is a real folder that holds one as a real file."""
        if not isinstance(_entry(self._root / AGENTS), Folder):
            return None
        for name in (MARKER, LEGACY_MARKER):
            marker = self._root / AGENTS / name
            if isinstance(_entry(marker), RegularFile):
                return marker
        return None


class FilesystemLinkFolder:
    """Implements LinkFolderTarget on a folder on disk."""

    def __init__(self, root: Path) -> None:
        self._root = root

    def inspect(self, paths: Sequence[str]) -> LinkFolderState:
        recorded = self._recorded()
        return LinkFolderState(
            root=str(self._root),
            entries={path: _entry(self._root / path) for path in (*paths, *recorded)},
            recorded=recorded,
        )

    def apply(self, plan: LinkPlan) -> None:
        self._root.mkdir(parents=True, exist_ok=True)
        for path in plan.remove:
            (self._root / path).unlink()
        for link in plan.links:
            path = self._root / link.link
            path.parent.mkdir(exist_ok=True)
            _replace_symlink(path, link.target)
        record = self._root / LINK_RECORD
        temporary = record.with_name(f"{record.name}.installing")
        temporary.write_text(json.dumps({link.link: link.target for link in plan.links}, indent=2) + "\n", "utf-8")
        os.replace(temporary, record)

    def _recorded(self) -> dict[str, str]:
        """The last install's record; one that is missing or unreadable claims no link, so none is removed."""
        record = self._root / LINK_RECORD
        if not isinstance(_entry(record), RegularFile):
            return {}
        try:
            links = json.loads(record.read_text(encoding="utf-8"))
        except ValueError:
            return {}
        if not isinstance(links, dict):
            return {}
        return {path: target for path, target in links.items() if isinstance(target, str)}


def _entry(path: Path) -> Entry:
    if path.is_symlink():
        written = os.path.normpath(os.path.join(path.parent, os.readlink(path)))
        return Symlink(target=os.path.realpath(path), written=written)
    if path.is_dir():
        return Folder()
    if path.exists():
        return RegularFile()
    return Missing()


def _replace_symlink(link: Path, target: str) -> None:
    """Point link at target in one rename, so the link never goes missing on the way."""
    temporary = link.with_name(f".{link.name}.installing")
    temporary.unlink(missing_ok=True)
    temporary.symlink_to(target)
    os.replace(temporary, link)


def _remove(path: Path) -> None:
    """Remove an installed agent; symlinks inside it are removed, never followed."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)
