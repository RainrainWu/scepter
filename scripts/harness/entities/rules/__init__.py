"""One pure function per family of rules in CLAUDE.md and .claude/rules/: (RepositorySnapshot) -> findings."""

from harness.entities.rules.agents import check_agents
from harness.entities.rules.bots import check_bot_references, check_souls
from harness.entities.rules.diagrams import check_diagram_changes, check_diagrams
from harness.entities.rules.layers import check_layers
from harness.entities.rules.lines import check_line_length
from harness.entities.rules.python_code import check_python_code
from harness.entities.rules.repository import check_no_hooks, check_work_content
from harness.entities.rules.skills import check_skills
from harness.entities.rules.work_home import check_work_home_paths

ALL_RULES = (
    check_skills,
    check_diagrams,
    check_agents,
    check_souls,
    check_bot_references,
    check_no_hooks,
    check_diagram_changes,
    check_work_content,
    check_work_home_paths,
    check_layers,
    check_python_code,
    check_line_length,
)
