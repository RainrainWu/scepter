"""Tests for the agents' memory: the rules on in-memory files, and the command line on a temporary folder."""

from datetime import date
from pathlib import Path

import pytest

from harness.adapters.markdown import parse
from harness.entities.files import TextFile
from harness.entities.memory import MemoryFolder
from harness.entities.policy import MEMORY_FILE_LIMIT, MEMORY_LIFETIMES
from harness.entities.rules.memory import check_memory
from harness.entrypoints import memory

TODAY = date(2027, 3, 1)
INDEX = "- [repos/alpha.md](repos/alpha.md): how alpha is built and tested; read when changing it.\n"
FILE = "# alpha\n\n## Testing\n_Fact, confirmed 2027-02-20._\n\n- Tests need a database.\n"


def found(file: str = FILE, index: str | None = INDEX) -> list[tuple[str, int, str]]:
    """What the rules report on a memory of one file and its index."""
    texts = {"worker/repos/alpha.md": file} | ({} if index is None else {"worker/MEMORY.md": index})
    files = tuple(parse(TextFile(path=path, text=text)) for path, text in texts.items())
    findings = check_memory(MemoryFolder(agent="worker", files=files), TODAY)
    return [(finding.path.removeprefix("worker/"), finding.line, finding.message) for finding in findings]


def section(text: str) -> str:
    return f"## Testing\n{text}\n"


class TestIndex:
    def test_a_valid_memory_has_nothing_to_review(self):
        assert found() == []

    def test_missing(self):
        assert found(index=None) == [("MEMORY.md", 1, "missing index")]

    def test_a_link_to_no_file_and_a_file_without_a_link(self):
        assert found(index="Files:\n\n- [beta](repos/beta.md): beta.\n") == [
            ("MEMORY.md", 3, "links worker/repos/beta.md, which does not exist"),
            ("repos/alpha.md", 1, "not in MEMORY.md"),
        ]

    def test_ignores_an_address(self):
        assert found(index=f"{INDEX}- [guide](https://example.com/guide.md): a guide.\n") == []


def test_a_file_over_the_limit():
    lines = FILE.count("\n")
    assert found(FILE + "- More.\n" * (MEMORY_FILE_LIMIT - lines)) == []
    assert found(FILE + "- More.\n" * (MEMORY_FILE_LIMIT - lines + 1)) == [
        ("repos/alpha.md", 1, f"{MEMORY_FILE_LIMIT + 1} lines; at most {MEMORY_FILE_LIMIT}")
    ]


class TestReviewDates:
    @pytest.mark.parametrize(
        ("kind", "last_day", "due_day"),
        [
            ("Temporary", "2027-02-16", "2027-02-15"),
            ("Fact", "2027-01-31", "2027-01-30"),
            ("Decision", "2027-01-01", "2026-12-31"),
            ("Closed", "2026-12-02", "2026-12-01"),
        ],
    )
    def test_each_kind_is_due_after_its_own_time(self, kind, last_day, due_day):
        assert found(section(f"_{kind}, confirmed {last_day}._")) == []
        assert found(section(f"_{kind}, confirmed {due_day}._")) == [
            ("repos/alpha.md", 1, '"Testing" has been due for review since 2027-03-01')
        ]

    def test_a_date_of_its_own(self):
        assert found(section("_Review by 2027-03-02._")) == []
        assert len(found(section("_Review by 2027-03-01._"))) == 1

    def test_entries_can_carry_it_instead_of_the_section(self):
        kept = "- One, wrapped\n  here. _Closed, confirmed 2027-02-01._"
        assert found(section(kept)) == []
        assert found(section(f"{kept}\n- Two. _Temporary, confirmed 2027-02-01._")) == [
            ("repos/alpha.md", 4, 'an entry in "Testing" has been due for review since 2027-02-15')
        ]
        assert "neither starts with" in found(section(f"{kept}\n- Two."))[0][2]

    def test_an_entry_can_be_due_before_its_section(self):
        text = "_Decision, confirmed 2027-02-20._\n\n- Until the fix. _Temporary, confirmed 2027-02-01._"
        assert [line for _, line, _ in found(section(text))] == [4]

    @pytest.mark.parametrize(
        ("text", "message"),
        [
            ("Tests need a database.", "neither starts with"),
            ("", "neither starts with"),
            ("_Habit, confirmed 2027-02-20._", "Habit is not one of Temporary, Fact, Decision, Closed"),
            ("_Fact, confirmed 2027-02-30._", "2027-02-30 is not a date"),
            ("_Fact, confirmed 2027-03-02._", "still to come"),
        ],
    )
    def test_a_section_without_a_valid_one(self, text, message):
        (finding,) = found(section(text))
        assert message in finding[2]

    def test_content_outside_a_section(self):
        for text in ("Alpha is old.\n\n" + FILE, "# alpha\n"):
            assert [message for _, _, message in found(text)] == [
                "holds content outside a section, so nothing says when it is due"
            ]


def test_the_shared_rules_name_every_kind():
    rules = Path(__file__).parents[2] / "agents/_shared/working-rules.md"
    text = rules.read_text(encoding="utf-8")
    assert [text.index(f"  - {kind}: ") for kind in MEMORY_LIFETIMES] == sorted(
        text.index(f"  - {kind}: ") for kind in MEMORY_LIFETIMES
    )


class TestCommandLine:
    def write(self, base: Path, file: str) -> list[str]:
        folder = base / "agent-memory/worker"
        (folder / "repos").mkdir(parents=True, exist_ok=True)
        (folder / "MEMORY.md").write_text(INDEX)
        (folder / "repos/alpha.md").write_text(file)
        return ["--work-home", str(base)]

    def test_exits_0_when_nothing_is_due(self, base, capsys):
        assert memory.main(self.write(base, FILE), today=TODAY) == 0
        assert capsys.readouterr().out == "OK: nothing to review, 1 agents checked.\n"

    def test_exits_1_and_names_places_but_never_content(self, base, capsys):
        arguments = self.write(base, section("_Temporary, confirmed 2027-01-01._\n\n- A detail."))
        assert memory.main(arguments, today=TODAY) == 1
        out = capsys.readouterr().out
        assert out == 'worker/repos/alpha.md:1: "Testing" has been due for review since 2027-01-15\n'

    def test_exits_2_without_a_memory_folder(self, base, capsys):
        assert memory.main(["--work-home", str(base)]) == 2
        assert "no folder at" in capsys.readouterr().err
