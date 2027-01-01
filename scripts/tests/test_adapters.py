"""Tests for the adapters and the command lines, on temporary folders and git repositories."""

import json
import re
import subprocess
from pathlib import Path
from typing import Any

import pytest
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from harness.adapters.criteria import TouchstoneCriteria
from harness.adapters.deny_list import EnvironmentDenyList
from harness.adapters.filesystem import FilesystemRepository
from harness.adapters.git import GitError, GitRepository
from harness.entities.model import DenyListTerms, DenyListUnusable
from harness.entities.policy import CRITERIA_FILE, CRITERIA_SELECTION, FINDINGS_FILE
from harness.entrypoints import check, command_line, install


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
    write(root / "agents" / "_shared" / "working-rules.md", "")
    write(root / "bots" / "_shared" / "collaboration.md", "")
    write(root / "profile" / "CLAUDE.md", "")
    write(root / "profile" / "output-specs.md", "")
    return root


class TestCriteria:
    root = Path(__file__).resolve().parents[2]
    files = TouchstoneCriteria().files(CRITERIA_SELECTION)

    def spec(self, path: str) -> dict[str, Any]:
        return json.loads((self.root / path).read_text(encoding="utf-8"))

    def review_problems(self, finding: dict[str, Any]) -> list[str]:
        """Check a review of one finding against code-maintainer's spec and the touchstone form it builds on."""
        form = Resource.from_contents(json.loads(self.files[FINDINGS_FILE]))
        registry = Registry().with_resource(f"../{FINDINGS_FILE}", form)
        spec = Draft202012Validator(self.spec("agents/code-maintainer/assets/review.schema.json"), registry=registry)
        change = {"change": "feat/one", "commit": "3f1c0d9", "findings": [finding], "dismissed": []}
        review = {"verdict": "changes required", "changes": [change], "checks_run": [], "edits_made": []}
        return [problem.message for problem in spec.iter_errors(review)]

    def test_the_review_specs_list_every_category_of_the_criteria(self):
        categories = re.findall(r"^## (.+)\n\n\| ID \|", self.files[CRITERIA_FILE], re.MULTILINE)
        change = self.spec("agents/code-maintainer/assets/review.schema.json")["properties"]["changes"]["items"]
        category = change["properties"]["findings"]["items"]["properties"]["category"]
        record = self.spec("skills/pr-review/assets/review.schema.json")["properties"]["pull_requests"]["items"]
        assert set(category["enum"]) == set(categories)
        assert set(record["properties"]["concern_categories"]["items"]["enum"]) == set(categories)

    def test_a_review_holds_touchstones_fields_and_its_own(self):
        place = {"path": "src/consumer.py", "start_line": 42, "end_line": 45}
        element = {"number": 1, "fact": "The queue can deliver twice", "reference": "infra/queue.tf:12"}
        shared = {"rule": "FU-007", "location": place, "elements": [element]}
        check = shared | {"handling": "check", "confirm": "The queue exists"}
        harm = {"occurrence": "normal use", "problem": "Stored twice", "consequence": "Wrong total"}
        fix = shared | harm | {"handling": "fix", "fix": "Skip it"}
        own = {"category": "Function", "reach": "module", "likely_copied": False, "recurring": False}
        assert self.review_problems(check) == []
        assert self.review_problems(fix | own) == []
        assert self.review_problems(fix) != []
        for missing in ("elements", "occurrence"):
            assert self.review_problems({name: value for name, value in (fix | own).items() if name != missing}) != []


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

    def test_scepter_passes_each_command_its_own_arguments(self, base, capsys):
        repository = str(base / "work")
        assert command_line.main(["memory", "--work-home", repository]) == 2
        assert f"no folder at {repository}" in capsys.readouterr().err
        for name in command_line.COMMANDS:
            with pytest.raises(SystemExit) as stopped:
                command_line.main([name, "--help"])
            assert stopped.value.code == 0
            assert f"usage: scepter.py {name}" in capsys.readouterr().out
        with pytest.raises(SystemExit) as stopped:
            command_line.main(["other"])
        assert stopped.value.code == 2
