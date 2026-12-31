"""What an install looks at, and what it plans to do."""

from pydantic import Field

from harness.entities.value import Value

AGENTS = "agents"
SKILLS = "skills"


class CriteriaSelection(Value):
    """The violations to import from touchstone, included by bundle or ID, such as SE-001, and excluded by ID."""

    include: tuple[str, ...]
    exclude_rules: tuple[str, ...] = ()


class Missing(Value):
    """Nothing is at the path."""


class RegularFile(Value):
    """A real file, not a symlink."""


class Folder(Value):
    """A real folder, not a symlink."""


class Symlink(Value):
    """A symlink, broken or not."""

    target: str  # every link on the way followed
    written: str = ""  # the path the link itself holds, made absolute


Entry = Missing | RegularFile | Folder | Symlink


class WorkHomeState(Value):
    """The work configuration folder as it is now; a path left out of entries holds nothing."""

    root: str
    entries: dict[str, Entry] = Field(default_factory=dict)
    agents_managed: bool = False  # an earlier install created the agents folder
    managed_agents: tuple[str, ...] = ()
    missing_targets: tuple[str, ...] = ()

    def entry(self, relative: str) -> Entry:
        return self.entries.get(relative, Missing())


class Link(Value):
    """A symlink to create or replace: the link, relative to the work configuration folder, and its absolute target."""

    link: str
    target: str


class RenderedAgent(Value):
    """An agent definition with its placeholder replaced, and the links and imported files beside it, by name."""

    name: str
    definition: str
    imports: dict[str, str] = Field(default_factory=dict)
    folders: tuple[Link, ...] = ()


class LinkFolderState(Value):
    """Another configuration folder, such as ~/.claude, as it is now."""

    root: str
    entries: dict[str, Entry] = Field(default_factory=dict)
    recorded: dict[str, str] = Field(default_factory=dict)  # each link the last install wrote, and its target

    def entry(self, relative: str) -> Entry:
        return self.entries.get(relative, Missing())


class LinkPlan(Value):
    """What an install links into another configuration folder, and which stale links it removes."""

    root: str
    links: tuple[Link, ...] = ()
    remove: tuple[str, ...] = ()
    problems: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()


class InstallPlan(Value):
    """Everything an install does, decided before anything is written; any problem refuses it all."""

    links: tuple[Link, ...] = ()
    remove_links: tuple[str, ...] = ()
    agents: tuple[RenderedAgent, ...] = ()
    remove_agents: tuple[str, ...] = ()
    replace_agents_symlink: bool = False
    replace_skills_symlink: bool = False
    linking: LinkPlan | None = None
    problems: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()

    @property
    def allowed(self) -> bool:
        return not self.problems and not (self.linking and self.linking.problems)
