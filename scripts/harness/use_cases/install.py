"""Plans an install into the work configuration folder and, on request, links into another one."""

import re
from collections.abc import Mapping

from harness.entities.installation import (
    AGENTS,
    SKILLS,
    Entry,
    Folder,
    InstallPlan,
    Link,
    LinkFolderState,
    LinkPlan,
    Missing,
    RegularFile,
    RenderedAgent,
    Symlink,
    WorkHomeState,
)
from harness.entities.model import RepositorySnapshot
from harness.entities.policy import AGENT_LINK_PREFIX, CRITERIA_SELECTION, HOME_PLACEHOLDER
from harness.use_cases.ports import CriteriaSource, LinkFolderTarget, RepositorySource, WorkHomeTarget


def link_targets(snapshot: RepositorySnapshot, repository_root: str) -> tuple[Link, ...]:
    """Skills are linked one by one, so what Claude Code writes in its skills folder stays out of the repository."""
    return (
        Link(link="CLAUDE.md", target=f"{repository_root}/profile/CLAUDE.md"),
        Link(link="output-specs.md", target=f"{repository_root}/profile/output-specs.md"),
        *(Link(link=path, target=f"{repository_root}/{path}") for path in skill_paths(snapshot)),
    )


def skill_paths(snapshot: RepositorySnapshot) -> tuple[str, ...]:
    return tuple(f"{SKILLS}/{skill.name}" for skill in snapshot.skills if skill.skill_md is not None)


def inspected_paths(snapshot: RepositorySnapshot) -> tuple[str, ...]:
    paths = ["CLAUDE.md", "output-specs.md", SKILLS, *skill_paths(snapshot), AGENTS]
    for name in snapshot.agent_names:
        paths += [f"{AGENTS}/{name}", f"{AGENTS}/{name}.md"]
    return tuple(paths)


def plan_installation(
    snapshot: RepositorySnapshot, state: WorkHomeState, repository_root: str, imports: Mapping[str, str]
) -> InstallPlan:
    problems: list[str] = []
    warnings: list[str] = []

    links = link_targets(snapshot, repository_root)
    # Earlier versions linked the whole skills folder; a path seen through that link is the repository's own.
    replace_skills_symlink = isinstance(state.entry(SKILLS), Symlink)
    checked = [link for link in links if not (replace_skills_symlink and link.link.startswith(f"{SKILLS}/"))]
    for relative in (*(link.link for link in checked), SKILLS, AGENTS):
        existing = state.entry(relative)
        if isinstance(existing, Symlink) and not is_inside(existing.target, repository_root):
            problems.append(
                f"{state.root}/{relative} links outside this repository, so it is not one this installer "
                "made; move it aside and re-run"
            )
    if isinstance(state.entry(SKILLS), RegularFile):
        problems.append(f"{state.root}/{SKILLS} exists and is not a folder; move it aside and re-run")
    for link in checked:
        if isinstance(state.entry(link.link), (RegularFile, Folder)):
            problems.append(f"{state.root}/{link.link} exists and is not a symlink; move it aside and re-run")
    for link in links:
        if link.target in state.missing_targets:
            warnings.append(f"{link.target} does not exist yet; the link will resolve once it does")

    agents: list[RenderedAgent] = []
    for agent in snapshot.agents:
        source = f"{repository_root}/{agent.path}"
        if agent.definition is None:
            warnings.append(f"skipping {source}, which has no {agent.name}.md")
            continue
        folders = tuple(
            Link(link=folder, target=f"{source}/{folder}")
            for folder, files in (("references", agent.references), ("assets", agent.assets))
            if files
        )
        definition = f"{agent.definition.text}\n{snapshot.shared_agent_rules.text}".replace(
            HOME_PLACEHOLDER, state.root
        )
        linked = {
            name: text
            for name, text in imports.items()
            if f"{AGENT_LINK_PREFIX}{agent.name}/{name}" in agent.definition.text
        }
        agents.append(
            RenderedAgent(
                name=agent.name,
                definition=definition,
                imports=linked,
                folders=folders,
            )
        )

    agents_folder = state.entry(AGENTS)
    managed = state.agents_managed
    if isinstance(agents_folder, (RegularFile, Folder)) and not managed:
        problems.append(f"{state.root}/{AGENTS} exists and was not created by this installer; move it aside and re-run")
    elif managed:
        # A user's own agent can share a name with one the repository adds later, as a folder or as the
        # single <name>.md file that /agents creates; it is never replaced or shadowed.
        for rendered in agents:
            if rendered.name in state.managed_agents:
                continue
            for path in (f"{AGENTS}/{rendered.name}", f"{AGENTS}/{rendered.name}.md"):
                if not isinstance(state.entry(path), Missing):
                    problems.append(
                        f"{state.root}/{path} was not installed by this installer, and the repository "
                        f"has an agent named {rendered.name}; move it aside and re-run"
                    )

    current = {link.link for link in links}
    return InstallPlan(
        links=links,
        remove_links=tuple(
            path
            for path, entry in state.entries.items()
            if path.startswith(f"{SKILLS}/")
            and path not in current
            and isinstance(entry, Symlink)
            and entry.target == f"{repository_root}/{path}"
        ),
        agents=tuple(agents),
        remove_agents=tuple(name for name in state.managed_agents if is_plain_folder_name(name)) if managed else (),
        # Earlier versions linked the whole agents folder; that link is replaced by a real folder.
        replace_agents_symlink=isinstance(agents_folder, Symlink),
        replace_skills_symlink=replace_skills_symlink,
        problems=tuple(problems),
        warnings=tuple(warnings),
    )


def folder_links(snapshot: RepositorySnapshot, work_home: str) -> tuple[Link, ...]:
    """The link for each skill and agent, through the work home, where the agents are rendered."""
    agents = [agent.name for agent in snapshot.agents if agent.definition is not None]
    return (
        *(Link(link=path, target=f"{work_home}/{path}") for path in skill_paths(snapshot)),
        *(Link(link=f"{AGENTS}/{name}.md", target=f"{work_home}/{AGENTS}/{name}/{name}.md") for name in agents),
    )


def inspected_link_paths(snapshot: RepositorySnapshot, work_home: str) -> tuple[str, ...]:
    return (".", SKILLS, AGENTS, *(link.link for link in folder_links(snapshot, work_home)))


def plan_linking(snapshot: RepositorySnapshot, state: LinkFolderState, work_home: str) -> LinkPlan:
    if state.root == work_home:
        return LinkPlan(root=state.root, problems=(f"{state.root} is the work configuration folder itself",))
    if isinstance(state.entry("."), RegularFile):
        return LinkPlan(root=state.root, problems=(f"{state.root} is a file, not a folder",))

    warnings: list[str] = []
    # A linked skills or agents folder leads somewhere else, perhaps into the repository, so nothing is written there.
    closed = tuple(group for group in (SKILLS, AGENTS) if not isinstance(state.entry(group), (Folder, Missing)))
    for group in closed:
        warnings.append(
            f"{state.root}/{group} is not a real folder, so it was left as it is and nothing linked into it"
        )

    wanted = [link for link in folder_links(snapshot, work_home) if link.link.split("/")[0] not in closed]
    links: list[Link] = []
    for link in wanted:
        existing = state.entry(link.link)
        if isinstance(existing, Missing) or is_own_link(state, link.link, existing, link.target):
            links.append(link)
        elif isinstance(existing, Symlink):
            warnings.append(f"{state.root}/{link.link} links to {existing.written}, so it was left as it is")
        else:
            warnings.append(f"{state.root}/{link.link} is not a link, so it was left as it is")

    current = {link.link for link in wanted}
    stale = tuple(
        path
        for path in state.recorded
        if path not in current
        and FOLDER_LINK.fullmatch(path)
        and path.split("/")[0] not in closed
        and is_own_link(state, path, state.entry(path))
    )
    return LinkPlan(root=state.root, links=tuple(links), remove=stale, warnings=tuple(warnings))


# The only paths an install links in another folder; a record that names any other is ignored.
FOLDER_LINK = re.compile(rf"{SKILLS}/[^/.][^/]*|{AGENTS}/[^/.][^/]*\.md")


def is_own_link(state: LinkFolderState, path: str, existing: Entry, target: str | None = None) -> bool:
    """Whether the link still holds what the last install wrote, or already what this one would."""
    return isinstance(existing, Symlink) and existing.written in (state.recorded.get(path), target)


def is_inside(path: str, folder: str) -> bool:
    return path == folder or path.startswith(folder.rstrip("/") + "/")


def is_plain_folder_name(name: str) -> bool:
    return bool(name) and "/" not in name and not name.startswith(".")


class InstallService:
    def __init__(
        self,
        repository: RepositorySource,
        criteria: CriteriaSource,
        work_home: WorkHomeTarget,
        repository_root: str,
        link_folder: LinkFolderTarget | None = None,
    ) -> None:
        self._repository = repository
        self._criteria = criteria
        self._work_home = work_home
        self._repository_root = repository_root
        self._link_folder = link_folder

    def run(self) -> InstallPlan:
        snapshot = self._repository.snapshot()
        targets = [link.target for link in link_targets(snapshot, self._repository_root)]
        state = self._work_home.inspect(inspected_paths(snapshot), targets)
        plan = plan_installation(snapshot, state, self._repository_root, self._criteria.files(CRITERIA_SELECTION))
        if self._link_folder is not None:
            link_state = self._link_folder.inspect(inspected_link_paths(snapshot, state.root))
            plan = plan.replace(linking=plan_linking(snapshot, link_state, state.root))
        if plan.allowed:
            self._work_home.apply(plan)
            if self._link_folder is not None and plan.linking is not None:
                self._link_folder.apply(plan.linking)
        return plan
