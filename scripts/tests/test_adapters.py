"""Tests for the adapters and the command lines, on temporary folders and git repositories."""

import json
import re
import subprocess
from pathlib import Path

import pytest

from harness.adapters.criteria import TouchstoneCriteria
from harness.adapters.deny_list import EnvironmentDenyList
from harness.adapters.filesystem import FilesystemRepository
from harness.adapters.git import GitError, GitRepository
from harness.entities.model import DenyListTerms, DenyListUnusable
from harness.entities.policy import CRITERIA_NAMES
from harness.entrypoints import check, install


def git(root: Path, *arguments: str) -> None:
    subprocess.run(["git", "-C", str(root), *arguments], check=True, capture_output=True)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def minimal_repository(root: Path) -> Path:
    """The smallest tree both command lines can read."""
    for folder in ("skills", "agents", "bots", "profile"):
        (root / folder).mkdir(parents=True, exist_ok=True)
    write(root / "README.md", "")
    write(root / "CLAUDE.md", "## Roster\n- Bots (created):\n- Skills (created):\n- Sub-agents (created):\n")
    write(root / "agents" / "_shared" / "working-rules.md", "")
    write(root / "profile" / "CLAUDE.md", "")
    write(root / "profile" / "output-specs.md", "")
    return root


class TestCriteria:
    def test_the_review_specs_list_every_category_of_the_criteria(self):
        root = Path(__file__).resolve().parents[2]
        categories = re.findall(r"^## (.+)$", TouchstoneCriteria().criteria(CRITERIA_NAMES), re.MULTILINE)
        agent = json.loads((root / "agents/code-maintainer/assets/review.schema.json").read_text(encoding="utf-8"))
        skill = json.loads((root / "skills/pr-review/assets/review.schema.json").read_text(encoding="utf-8"))
        record = skill["properties"]["pull_requests"]["items"]["properties"]["concern_categories"]
        assert set(agent["$defs"]["category"]["enum"]) == set(categories)
        assert set(record["items"]["enum"]) == set(categories)


class TestGit:
    def test_lists_names_with_spaces_and_non_ascii_letters_exactly(self, base):
        for name in ("plain.md", "my notes.md", "café.md"):
            write(base / name, "text\n")
        git(base, "init", "-q")
        git(base, "add", ".")
        assert sorted(GitRepository(base).tracked_paths()) == ["café.md", "my notes.md", "plain.md"]

    def test_a_failure_is_raised_not_read_as_no_files(self, base):
        with pytest.raises(GitError, match="git ls-files failed"):
            GitRepository(base).tracked_paths()

    def test_a_base_is_never_read_as_an_option(self, base):
        git(base, "init", "-q")
        changes = GitRepository(base).changed_since(f"--output={base / 'written'}")
        assert changes.error is not None
        assert not (base / "written").exists()


class TestFilesystem:
    def test_scans_every_tracked_text_file_and_skips_binary_ones(self, base):
        minimal_repository(base)
        write(base / "docs" / "main.svg", "<svg/>\n")
        write(base / ".github" / "CODEOWNERS", "* @owner\n")
        (base / "image.png").write_bytes(b"\x89PNG\xff\xfe")
        tracked = ["docs/main.svg", ".github/CODEOWNERS", "image.png", "README.md"]
        snapshot = FilesystemRepository(base, lambda: tracked).snapshot()
        assert [file.path for file in snapshot.tracked_text_files] == [
            "docs/main.svg",
            ".github/CODEOWNERS",
            "README.md",
        ]

    def test_lists_every_file_in_an_agent_folder(self, base):
        minimal_repository(base)
        write(base / "agents" / "worker" / "worker.md", "")
        write(base / "agents" / "worker" / "references" / "notes.txt", "notes\n")
        (base / "agents" / "worker" / "assets").mkdir()
        (base / "agents" / "worker" / "assets" / "logo.png").write_bytes(b"\xff\xfe")
        agent = FilesystemRepository(base, lambda: ()).snapshot().agents[0]
        assert list(agent.references) == ["notes.txt"]
        assert agent.assets == {"logo.png": None}

    def test_leaves_out_the_skills_claude_code_syncs(self, base):
        minimal_repository(base)
        write(base / "skills" / "alpha" / "SKILL.md", "")
        write(base / "skills" / "synced" / "account" / "other" / "SKILL.md", "")
        assert FilesystemRepository(base, lambda: ()).snapshot().skill_names == ("alpha",)

    def test_reads_every_diagram_folder_with_or_without_a_skill(self, base):
        minimal_repository(base)
        (base / "skills" / "alpha").mkdir()
        write(base / "docs" / "skills" / "gone" / "main.json", "{}")
        write(base / "docs" / "skills" / "README.md", "")
        assert sorted(FilesystemRepository(base, lambda: ()).snapshot().diagrams) == ["gone"]


class TestDenyListFile:
    def test_reads_terms_and_skips_comments(self, base):
        write(base / "terms.txt", "# a comment\nacme\n\n  globex  \n")
        loaded = EnvironmentDenyList({"HARNESS_DENY_LIST": str(base / "terms.txt")}, base / "repo").load()
        assert loaded == DenyListTerms(terms=("acme", "globex"))

    def test_no_variable_means_a_list_with_no_terms(self, base):
        assert EnvironmentDenyList({}, base).load() == DenyListTerms(terms=())

    def test_refuses_a_list_inside_the_repository(self, base):
        write(base / "terms.txt", "acme\n")
        loaded = EnvironmentDenyList({"HARNESS_DENY_LIST": str(base / "terms.txt")}, base).load()
        assert loaded == DenyListUnusable(reason="the deny list must live outside this repository")


class TestCommandLines:
    def test_check_fails_when_git_cannot_list_the_files(self, base, capsys):
        assert check.main([], root=minimal_repository(base)) == 1
        assert "git ls-files failed" in capsys.readouterr().err

    def test_check_without_a_deny_list_passes_and_says_nothing_about_it(self, base, monkeypatch, capsys):
        repository = minimal_repository(base)
        git(repository, "init", "-q")
        monkeypatch.delenv("HARNESS_DENY_LIST", raising=False)
        assert check.main([], root=repository) == 0
        assert "deny" not in capsys.readouterr().out.lower()

    def test_install_expands_the_home_folder_in_the_work_home(self, base, monkeypatch):
        repository, home = minimal_repository(base / "repository"), base / "home"
        monkeypatch.setenv("HOME", str(home))
        assert install.main(["--work-home=~/work"], root=repository) == 0
        assert (home / "work" / "agents").is_dir()

    def test_install_exits_1_and_writes_nothing_on_a_refusal(self, base):
        repository, work = minimal_repository(base / "repository"), base / "work"
        write(work / "CLAUDE.md", "the user's own profile")
        assert install.main(["--work-home", str(work)], root=repository) == 1
        assert sorted(path.name for path in work.iterdir()) == ["CLAUDE.md"]

    def test_install_links_into_a_folder_and_says_what_it_did_not_link(self, base, monkeypatch, capsys):
        repository, home = minimal_repository(base / "repository"), base / "home"
        monkeypatch.setenv("HOME", str(home))
        assert install.main(["--work-home=~/work", "--link-into=~/other"], root=repository) == 0
        assert (home / "other").is_dir()
        assert "CLAUDE.md and output-specs.md were not linked" in capsys.readouterr().out.splitlines()[-1]

    def test_install_refuses_to_link_into_the_work_home_under_another_name(self, base, capsys):
        repository, work, alias = minimal_repository(base / "repository"), base / "work", base / "alias"
        work.mkdir()
        alias.symlink_to(work)
        assert install.main(["--work-home", str(work), "--link-into", str(alias)], root=repository) == 1
        assert "is the work configuration folder itself" in capsys.readouterr().err
        assert list(work.iterdir()) == []
