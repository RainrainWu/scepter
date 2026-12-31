"""Tests for the installer: the plan on in-memory state, and the work home adapter on a temporary folder."""

import json
import os
from collections.abc import Iterable
from pathlib import Path

import pytest

from harness.adapters.work_home import LEGACY_MARKER, LINK_RECORD, MARKER, FilesystemLinkFolder, FilesystemWorkHome
from harness.entities.files import TextFile
from harness.entities.installation import (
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
from harness.entities.model import AgentFolder, RepositorySnapshot
from harness.entities.policy import CRITERIA_FILE, CRITERIA_SELECTION, FINDINGS_FILE, HOME_PLACEHOLDER
from harness.use_cases.install import InstallService, inspected_paths, plan_installation, plan_linking
from tests.samples import AGENT_MD, StaticCriteria, StaticRepository, valid_snapshot, with_agent_md

REPOSITORY = "/repository"
WORK_HOME = "/work & home"
OWN_SYMLINK = Symlink(target="/repository/agents")
FOREIGN_SYMLINK = Symlink(target="/elsewhere/agents")
LINK_FOLDER = "/other"
IMPORTS = {CRITERIA_FILE: "# Review criteria\n", FINDINGS_FILE: "{}"}
IMPORTING_AGENT_MD = f"{AGENT_MD}- {HOME_PLACEHOLDER}/agents/worker/{CRITERIA_FILE}: before a verdict.\n"
SKILL_LINK = ("skills/alpha", f"{WORK_HOME}/skills/alpha")
AGENT_LINK = ("agents/worker.md", f"{WORK_HOME}/agents/worker/worker.md")


def state(entries: dict[str, Entry] | None = None, managed: Iterable[str] | None = None) -> WorkHomeState:
    """The work home with these entries; managed lists the agents an earlier install put in its agents folder."""
    return WorkHomeState(
        root=WORK_HOME, entries=entries or {}, agents_managed=managed is not None, managed_agents=tuple(managed or ())
    )


def plan(work_home: WorkHomeState) -> InstallPlan:
    return plan_installation(valid_snapshot(), work_home, REPOSITORY, IMPORTS)


class TestPlan:
    def test_a_fresh_install_links_and_renders(self):
        fresh = plan(state())
        assert fresh.allowed
        assert [(link.link, link.target) for link in fresh.links] == [
            ("CLAUDE.md", "/repository/profile/CLAUDE.md"),
            ("output-specs.md", "/repository/profile/output-specs.md"),
            ("skills/alpha", "/repository/skills/alpha"),
        ]
        agent = fresh.agents[0]
        assert HOME_PLACEHOLDER not in agent.definition
        assert f"{WORK_HOME}/agent-memory/worker/" in agent.definition, "a path is copied as written, & included"
        assert [link.target for link in agent.folders] == [
            "/repository/agents/worker/references",
            "/repository/agents/worker/assets",
        ]

    def test_appends_the_shared_rules_to_every_agent(self):
        rules = TextFile(path="agents/_shared/working-rules.md", text=f"See {HOME_PLACEHOLDER}.\n")
        shared = plan_installation(valid_snapshot().replace(shared_agent_rules=rules), state(), REPOSITORY, IMPORTS)
        assert shared.agents[0].definition.endswith(f"when returning.\n\nSee {WORK_HOME}.\n")

    def test_gives_an_agent_only_the_imported_files_it_links(self):
        importing = with_agent_md(valid_snapshot(), IMPORTING_AGENT_MD)
        assert plan_installation(importing, state(), REPOSITORY, IMPORTS).agents[0].imports == {
            CRITERIA_FILE: IMPORTS[CRITERIA_FILE]
        }
        assert plan(state()).agents[0].imports == {}

    def test_refuses_real_files_and_an_agents_folder_it_did_not_create(self):
        refused = plan(state({"CLAUDE.md": RegularFile(), "agents": Folder()}))
        assert not refused.allowed
        assert len(refused.problems) == 2

    def test_never_replaces_a_users_own_agent_of_the_same_name(self):
        refused = plan(state({"agents": Folder(), "agents/worker.md": RegularFile()}, managed=["other"]))
        assert "agents/worker.md was not installed by this installer" in refused.problems[0]

    def test_replaces_only_the_agents_it_installed(self):
        replaced = plan(
            state({"agents": Folder(), "agents/worker": Folder()}, managed=["worker", "../escape", ".hidden"])
        )
        assert replaced.allowed
        assert replaced.remove_agents == ("worker",)

    def test_replaces_the_agents_symlink_of_earlier_versions(self):
        replaced = plan(state({"agents": OWN_SYMLINK}))
        assert replaced.allowed and replaced.replace_agents_symlink

    def test_refuses_a_symlink_that_leads_outside_the_repository(self):
        refused = plan(state({"agents": FOREIGN_SYMLINK, "skills": FOREIGN_SYMLINK}))
        assert len(refused.problems) == 2
        assert "links outside this repository" in refused.problems[0]

    def test_replaces_the_skills_symlink_of_earlier_versions(self):
        seen_through_it: dict[str, Entry] = {"skills": Symlink(target="/repository/skills"), "skills/alpha": Folder()}
        replaced = plan(state(seen_through_it))
        assert replaced.allowed and replaced.replace_skills_symlink

    @pytest.mark.parametrize("existing", [RegularFile(), Folder(), FOREIGN_SYMLINK])
    def test_never_replaces_a_users_own_skill_of_the_same_name(self, existing):
        refused = plan(state({"skills": Folder(), "skills/alpha": existing}))
        assert len(refused.problems) == 1 and "/skills/alpha" in refused.problems[0]

    def test_removes_only_its_own_links_to_skills_the_repository_dropped(self):
        entries: dict[str, Entry] = {
            "skills": Folder(),
            "skills/gone": Symlink(target="/repository/skills/gone"),
            "skills/renamed": Symlink(target="/repository/skills/alpha"),
            "skills/mine": Symlink(target="/elsewhere/mine"),
            "skills/synced": Folder(),
        }
        assert plan(state(entries)).remove_links == ("skills/gone",)

    def test_warns_about_a_missing_link_target(self):
        warned = plan(WorkHomeState(root=WORK_HOME, missing_targets=("/repository/profile/CLAUDE.md",)))
        assert warned.allowed
        assert warned.warnings == (
            "/repository/profile/CLAUDE.md does not exist yet; the link will resolve once it does",
        )

    def test_skips_an_agent_without_a_definition(self):
        snapshot = valid_snapshot().replace(agents=(AgentFolder(name="empty", definition=None),))
        skipped = plan_installation(snapshot, state(), REPOSITORY, IMPORTS)
        assert skipped.agents == ()
        assert "which has no empty.md" in skipped.warnings[0]


def linking(entries: dict[str, Entry] | None = None, recorded: dict[str, str] | None = None) -> LinkPlan:
    folder = LinkFolderState(root=LINK_FOLDER, entries=entries or {}, recorded=recorded or {})
    return plan_linking(valid_snapshot(), folder, WORK_HOME)


def pairs(plan: LinkPlan) -> list[tuple[str, str]]:
    return [(link.link, link.target) for link in plan.links]


class TestLinkPlan:
    def test_links_each_skill_and_agent_and_nothing_from_the_profile(self):
        fresh = linking()
        assert pairs(fresh) == [SKILL_LINK, AGENT_LINK]
        assert (fresh.remove, fresh.problems, fresh.warnings) == ((), (), ())

    def test_refuses_the_work_home_itself_and_a_file(self):
        same = plan_linking(valid_snapshot(), LinkFolderState(root=WORK_HOME), WORK_HOME)
        assert same.links == () and "is the work configuration folder itself" in same.problems[0]
        file = linking({".": RegularFile()})
        assert file.links == () and "is a file" in file.problems[0]

    @pytest.mark.parametrize("existing", [RegularFile(), Folder(), Symlink(target="/mine", written="/mine")])
    def test_keeps_what_the_user_has_under_the_same_name_and_goes_on(self, existing):
        kept = linking({"skills/alpha": existing})
        assert pairs(kept) == [AGENT_LINK]
        assert len(kept.warnings) == 1 and "/other/skills/alpha" in kept.warnings[0]

    def test_judges_a_link_by_the_path_it_holds_not_where_that_leads(self):
        resolved = "/repository/skills/alpha"
        own = Symlink(target=resolved, written=SKILL_LINK[1])
        assert SKILL_LINK in pairs(linking({"skills/alpha": own}))
        straight_to_the_repository = Symlink(target=resolved, written=resolved)
        assert SKILL_LINK not in pairs(linking({"skills/alpha": straight_to_the_repository}))

    def test_moves_its_own_link_when_the_work_home_moved(self):
        before = "/old work/skills/alpha"
        moved = linking({"skills/alpha": Symlink(target=before, written=before)}, {"skills/alpha": before})
        assert SKILL_LINK in pairs(moved) and moved.warnings == ()

    def test_removes_only_links_it_recorded_and_that_are_unchanged(self):
        def link(path: str) -> Symlink:
            return Symlink(target=path, written=path)

        gone = f"{WORK_HOME}/skills/gone"
        entries: dict[str, Entry] = {
            "skills/gone": link(gone),
            "skills/changed": link("/mine"),
            "skills/replaced": Folder(),
            "skills/unrecorded": link(f"{WORK_HOME}/skills/unrecorded"),
            "settings": link(gone),
            "skills/../settings": link(gone),
        }
        recorded = dict.fromkeys([path for path in entries if path != "skills/unrecorded"], gone)
        assert linking(entries, recorded).remove == ("skills/gone",)

    def test_leaves_a_linked_skills_or_agents_folder_alone(self):
        recorded = {"skills/gone": "/x"}
        entries: dict[str, Entry] = {
            "skills": Symlink(target="/repository/skills", written="/repository/skills"),
            "skills/gone": Symlink(target="/x", written="/x"),
        }
        kept = linking(entries, recorded)
        assert pairs(kept) == [AGENT_LINK] and kept.remove == ()
        assert "/other/skills is not a real folder" in kept.warnings[0]


class Disk:
    """A repository with one agent, and a work home to install it into, on a temporary folder."""

    def __init__(self, base: Path):
        self.base = base
        self.repository = base / "repository"
        for folder in ("profile", "skills", "agents/worker/references", "agents/worker/assets"):
            (self.repository / folder).mkdir(parents=True)
        self.work_home = base / "work"
        self.agents = self.work_home / "agents"

    def install(self, snapshot: RepositorySnapshot | None = None) -> InstallPlan:
        service = InstallService(
            StaticRepository(snapshot or valid_snapshot()),
            StaticCriteria(),
            FilesystemWorkHome(self.work_home),
            str(self.repository),
        )
        return service.run()


@pytest.fixture
def disk(base: Path) -> Disk:
    return Disk(base)


class TestWorkHomeOnDisk:
    def test_installs_and_reinstalls(self, disk):
        for _ in range(2):
            assert disk.install().allowed
        assert (disk.agents / MARKER).read_text() == "worker\n"
        assert os.readlink(disk.work_home / "skills" / "alpha") == str(disk.repository / "skills" / "alpha")
        assert (disk.agents / "worker" / "references").is_symlink()
        assert f"{disk.work_home}/agent-memory/worker/" in (disk.agents / "worker" / "worker.md").read_text()
        assert [path.name for path in disk.work_home.iterdir() if path.name.startswith(".")] == [], (
            "no staging folder or temporary link is left behind"
        )

    def test_writes_the_criteria_and_removes_them_when_no_longer_linked(self, disk):
        criteria = disk.agents / "worker" / CRITERIA_FILE
        disk.install(with_agent_md(valid_snapshot(), IMPORTING_AGENT_MD))
        assert criteria.read_text() == " ".join(CRITERIA_SELECTION.include)
        assert not (disk.agents / "worker" / FINDINGS_FILE).exists()
        disk.install()
        assert not criteria.exists()

    def test_takes_over_a_shell_install_and_keeps_other_agents(self, disk):
        (disk.agents / "worker").mkdir(parents=True)
        (disk.agents / "worker" / "stale.md").write_text("old")
        (disk.agents / "mine.md").write_text("the user's own agent")
        (disk.agents / LEGACY_MARKER).write_text("worker\n")
        assert disk.install().allowed
        assert not (disk.agents / "worker" / "stale.md").exists()
        assert (disk.agents / "mine.md").exists()
        assert not (disk.agents / LEGACY_MARKER).exists()
        assert (disk.agents / MARKER).read_text() == "worker\n"

    def test_a_refusal_writes_nothing(self, disk):
        disk.agents.mkdir(parents=True)
        (disk.agents / "worker.md").write_text("the user's own agent")
        assert not disk.install().allowed
        assert sorted(path.name for path in disk.work_home.rglob("*")) == ["agents", "worker.md"]

    def test_a_marker_in_a_symlinked_agents_folder_is_not_an_earlier_install(self, disk):
        mine = disk.base / "mine"
        mine.mkdir()
        (mine / MARKER).write_text("worker\n")
        disk.work_home.mkdir()
        disk.agents.symlink_to(mine)
        inspected = FilesystemWorkHome(disk.work_home).inspect(["agents"], [])
        assert not inspected.agents_managed and inspected.managed_agents == ()

    def test_replaces_an_earlier_agents_symlink_and_drops_removed_agents(self, disk):
        disk.work_home.mkdir()
        disk.agents.symlink_to(disk.repository / "agents")
        assert disk.install().allowed
        assert not disk.agents.is_symlink()
        (disk.agents / "dropped").mkdir()
        (disk.agents / MARKER).write_text("worker\ndropped\n")
        assert disk.install().allowed
        assert not (disk.agents / "dropped").exists()
        assert (disk.repository / "agents" / "worker").is_dir(), "the repository is never touched"

    def test_moves_what_claude_code_wrote_out_of_the_repository_and_drops_removed_skills(self, disk):
        disk.work_home.mkdir()
        skills = disk.work_home / "skills"
        skills.symlink_to(disk.repository / "skills")
        for name in ("synced", ".trash"):
            (skills / name / "account").mkdir(parents=True)
        assert disk.install().allowed
        assert sorted(path.name for path in skills.iterdir()) == [".trash", "alpha", "synced"]
        assert (skills / "synced" / "account").is_dir()
        assert list((disk.repository / "skills").iterdir()) == []
        disk.install(valid_snapshot().replace(skills=()))
        assert sorted(path.name for path in skills.iterdir()) == [".trash", "synced"]

    def test_refuses_a_symlink_the_user_made(self, disk):
        mine = disk.base / "mine"
        mine.mkdir()
        disk.work_home.mkdir()
        disk.agents.symlink_to(mine)
        assert not disk.install().allowed
        assert os.readlink(disk.agents) == str(mine)

    def test_a_failed_render_leaves_the_installed_agents_as_they_were(self, disk, monkeypatch):
        assert disk.install().allowed
        installed = (disk.agents / "worker" / "worker.md").read_text()
        write_text = Path.write_text

        def fail_in_staging(path, *arguments, **options):
            if ".agents-staging" in str(path):
                raise OSError("disk full")
            return write_text(path, *arguments, **options)

        monkeypatch.setattr(Path, "write_text", fail_in_staging)
        with pytest.raises(OSError, match="disk full"):
            disk.install()
        monkeypatch.undo()
        assert (disk.agents / "worker" / "worker.md").read_text() == installed
        assert [path.name for path in disk.work_home.iterdir() if path.name.startswith(".agents-staging")] == []

    def test_inspects_what_the_plan_asks_about(self, disk):
        paths = inspected_paths(valid_snapshot())
        assert "agents/worker.md" in paths
        inspected = FilesystemWorkHome(disk.work_home).inspect(paths, [str(disk.base / "missing")])
        assert inspected.missing_targets == (str(disk.base / "missing"),)
        assert inspected.entry("agents") == Missing()


class LinkedDisk(Disk):
    """A Disk whose installs also link into another folder."""

    def __init__(self, base: Path):
        super().__init__(base)
        (self.repository / "skills" / "alpha").mkdir()
        self.folder = base / "claude"
        self.skill = self.folder / "skills" / "alpha"
        self.agent = self.folder / "agents" / "worker.md"

    def link(self, snapshot: RepositorySnapshot | None = None, folder: Path | None = None) -> InstallPlan:
        return InstallService(
            StaticRepository(snapshot or valid_snapshot()),
            StaticCriteria(),
            FilesystemWorkHome(self.work_home),
            str(self.repository),
            FilesystemLinkFolder(folder or self.folder),
        ).run()


@pytest.fixture
def linked(base: Path) -> LinkedDisk:
    return LinkedDisk(base)


def tree(folder: Path) -> dict[str, str]:
    """Every path under the folder, with a link's target or a file's text."""
    return {
        str(path.relative_to(folder)): os.readlink(path)
        if path.is_symlink()
        else ("" if path.is_dir() else path.read_text())
        for path in folder.rglob("*")
    }


class TestLinkFolderOnDisk:
    def test_creates_the_folder_and_installs_repeatedly_with_the_same_result(self, linked):
        assert linked.link().allowed
        first = tree(linked.folder)
        assert set(first) == {"skills", "skills/alpha", "agents", "agents/worker.md", LINK_RECORD}, (
            "CLAUDE.md and output-specs.md are not linked"
        )
        assert first["skills/alpha"] == str(linked.work_home / "skills" / "alpha") and linked.skill.is_dir()
        assert first["agents/worker.md"] == str(linked.agents / "worker" / "worker.md")
        assert "agent-memory/worker" in linked.agent.read_text(), "the link leads to the rendered definition"
        again = linked.link().linking
        assert again is not None and again.warnings == ()
        assert tree(linked.folder) == first

    def test_leaves_everything_else_in_the_folder_alone(self, linked):
        (linked.folder / "skills" / "mine").mkdir(parents=True)
        (linked.folder / "agents").mkdir()
        (linked.folder / "agents" / "mine.md").write_text("the user's own agent")
        (linked.folder / "skills" / "dangling").symlink_to(linked.base / "nowhere")
        before = tree(linked.folder)
        linked.link()
        assert before.items() <= tree(linked.folder).items()

    def test_keeps_a_same_name_file_and_a_foreign_link(self, linked):
        (linked.folder / "skills").mkdir(parents=True)
        (linked.folder / "agents").mkdir()
        linked.agent.write_text("the user's own agent")
        linked.skill.symlink_to(linked.base / "nowhere")
        for _ in range(2):
            plan = linked.link().linking
            assert plan is not None and len(plan.warnings) == 2 and plan.links == ()
        assert linked.agent.read_text() == "the user's own agent"
        assert os.readlink(linked.skill) == str(linked.base / "nowhere")

    def test_removes_the_links_of_a_dropped_skill_and_agent_though_they_are_broken(self, linked):
        linked.link()
        (linked.repository / "skills" / "alpha").rmdir()
        assert linked.link(valid_snapshot().replace(skills=(), agents=())).allowed
        assert not linked.skill.is_symlink() and not linked.agent.is_symlink()
        assert json.loads((linked.folder / LINK_RECORD).read_text()) == {}

    def test_keeps_a_dropped_skills_link_the_user_changed(self, linked):
        linked.link()
        linked.skill.unlink()
        linked.skill.symlink_to(linked.base / "mine")
        linked.link(valid_snapshot().replace(skills=()))
        assert os.readlink(linked.skill) == str(linked.base / "mine")

    @pytest.mark.parametrize("record", ["not json", "[]", '{"skills/alpha": 1}'])
    def test_an_unreadable_record_removes_nothing(self, linked, record):
        linked.link()
        (linked.folder / LINK_RECORD).write_text(record)
        linked.link(valid_snapshot().replace(skills=()))
        assert linked.skill.is_symlink()

    def test_refuses_the_work_home_and_writes_nothing(self, linked):
        assert not linked.link(folder=linked.work_home).allowed
        assert not linked.work_home.exists()

    def test_a_refused_install_links_nothing(self, linked):
        linked.work_home.mkdir()
        (linked.work_home / "CLAUDE.md").write_text("the user's own profile")
        assert not linked.link().allowed
        assert not linked.folder.exists()

    def test_the_work_home_is_the_same_with_and_without_linking(self, linked):
        plan = linked.install()
        before = tree(linked.work_home)
        assert plan.linking is None and not linked.folder.exists()
        linked.link()
        assert tree(linked.work_home) == before
