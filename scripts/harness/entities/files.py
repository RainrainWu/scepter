"""Files as the rules read them, already parsed by the adapters; line numbers are the file's, from 1."""

from collections.abc import Mapping

from harness.entities.value import Value


class TextFile(Value):
    """A file's path, relative to the repository root, and its text."""

    path: str
    text: str

    @property
    def lines(self) -> tuple[str, ...]:
        lines = self.text.split("\n")
        return tuple(lines[:-1] if lines and lines[-1] == "" else lines)

    @property
    def name(self) -> str:
        return self.path.rsplit("/", 1)[-1]


# Every file in a folder by name; None for a file that is not UTF-8 text.
FolderFiles = Mapping[str, TextFile | None]


def text_files(files: FolderFiles) -> tuple[TextFile, ...]:
    """The files that are text, in name order."""
    return tuple(file for _, file in sorted(files.items()) if file is not None)


class Block(Value):
    """A list item or a top-level paragraph: its first line, and its first paragraph's text, wrapped lines joined."""

    line: int
    text: str


class Section(Value):
    """A level-two heading and everything up to the next one."""

    name: str
    line: int
    lines: tuple[str, ...]
    items: tuple[Block, ...] = ()
    paragraphs: tuple[Block, ...] = ()
    subsections: tuple[str, ...] = ()


class Document(Value):
    """A parsed Markdown file."""

    file: TextFile
    frontmatter: Mapping[str, object] | None
    problem: str  # why frontmatter is None, when the file has one
    body_start: int  # how many lines the frontmatter spans
    body: tuple[str, ...]
    sections: tuple[Section, ...]
    items: tuple[Block, ...]
    tables: tuple[int, ...]
    ordered_lists: tuple[int, ...]
    paragraphs: tuple[Block, ...] = ()
    verbatim: tuple[int, ...] = ()  # lines of table rows, code blocks and HTML blocks
    links: tuple[Block, ...] = ()  # where each link points, at the line its block starts

    @property
    def section_names(self) -> tuple[str, ...]:
        return tuple(section.name for section in self.sections)

    def section(self, name: str) -> Section:
        return next(section for section in self.sections if section.name == name)

    @property
    def fields(self) -> Mapping[str, object]:
        return self.frontmatter or {}


class Spec(Value):
    """An output spec as read; a problem field says why it is not valid."""

    value: object = None
    json_problem: tuple[int, str] | None = None
    schema_problem: str = ""
