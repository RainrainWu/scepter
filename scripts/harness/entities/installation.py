"""What installing looks at and plans to do, in the work configuration folder and in a folder that links into it."""

from pydantic import Field

from harness.entities.value import Value

AGENTS = "agents"
SKILLS = "skills"


class Missing(Value):
    """Nothing is at the path."""


class RegularFile(Value):
    """A real file, not a symlink."""


class Folder(Value):
    """A real folder, not a symlink."""


class Symlink(Value):
    """A symlink, broken or not.

    target is the absolute path it resolves to, every link on the way followed. written is the path the
    link itself holds, made absolute but not followed: resolving a link into the work configuration
    folder leads on to the repository, so only the written path says where the link was pointed.
    """

    target: str
    written: str = ""


Entry = Missing | RegularFile | Folder | Symlink


class WorkHomeState(Value):
    """The work configuration folder as it is now.

    entries holds every path the plan asks about, relative to root; a path left out holds nothing.
    agents_managed says the agents folder is a real folder an earlier install created, and
    managed_agents lists the agents that install put there.
    missing_targets lists the link targets in the repository that do not exist yet.
    """

    root: str
    entries: dict[str, Entry] = Field(default_factory=dict)
    agents_managed: bool = False
    managed_agents: tuple[str, ...] = ()
    missing_targets: tuple[str, ...] = ()

    def entry(self, relative: str) -> Entry:
        return self.entries.get(relative, Missing())


class Link(Value):
    """A symlink to create or replace: the link, relative to the work configuration folder, and its absolute target."""

    link: str
    target: str


class RenderedAgent(Value):
    """An agent definition with its placeholder replaced, and the repository folders its install links to by name."""

    name: str
    definition: str
    folders: tuple[Link, ...] = ()


class LinkFolderState(Value):
    """Another configuration folder, such as ~/.claude, as it is now.

    entries holds every path the plan asks about and every recorded one, relative to root. recorded is
    what the last install linked there: each link and the target it wrote.
    """

    root: str
    entries: dict[str, Entry] = Field(default_factory=dict)
    recorded: dict[str, str] = Field(default_factory=dict)

    def entry(self, relative: str) -> Entry:
        return self.entries.get(relative, Missing())


class LinkPlan(Value):
    """What an install links into another configuration folder: links to create or replace, and stale ones to remove."""

    root: str
    links: tuple[Link, ...] = ()
    remove: tuple[str, ...] = ()
    problems: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()


class InstallPlan(Value):
    """Everything an install does, decided before anything is written.

    problems are refusals: when there is one, nothing is written. warnings never stop the install.
    linking is set only when the install also links into another configuration folder.
    """

    links: tuple[Link, ...] = ()
    agents: tuple[RenderedAgent, ...] = ()
    remove_agents: tuple[str, ...] = ()
    replace_agents_symlink: bool = False
    linking: LinkPlan | None = None
    problems: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()

    @property
    def allowed(self) -> bool:
        return not self.problems and not (self.linking and self.linking.problems)
