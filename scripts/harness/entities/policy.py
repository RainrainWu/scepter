"""The thresholds and fixed values CLAUDE.md sets. Change them here when CLAUDE.md changes."""

from harness.entities.installation import CriteriaSelection

BODY_LIMIT = 65
LINE_LIMIT = 100  # characters in a line of Markdown
CONTENTS_MINIMUM = 2  # sections from which a reference lists them in a table of contents
SOUL_LIMIT = 100
SOUL_SECTIONS = ("Scope", "Peer", "Initiative", "Delivery", "Iteration")
SKILL_SECTIONS = ("Goal", "Invariants", "Contract", "Process", "Heuristics", "References")
REFERENCE_TYPES = ("Criteria", "Method", "Practice", "Communication")
AGENT_SECTIONS = ("Responsibilities", "Invariants", "Heuristics", "Memories", "Communication", "References")
GOAL_LIMIT = 3
HEURISTIC_LIMIT = 5
CONTRACT_LABELS = ("Inputs", "Scope", "Output", "User gates")
EFFORTS = frozenset({"low", "medium", "high", "xhigh", "max"})
AGENT_MODEL = "claude-opus-5-6"
AGENT_EFFORT = "high"
AGENT_MEMORY = "user"
HOME_PLACEHOLDER = "{{CLAUDE_WORK_HOME}}"
AGENT_LINK_PREFIX = f"{HOME_PLACEHOLDER}/agents/"
CRITERIA_FILE = "review-criteria.md"  # installed from touchstone beside the definition of each agent that links it
CRITERIA_SELECTION = CriteriaSelection(include=("core", "service", "event-driven", "infrastructure"))
HOOK_DIRECTORIES = (".githooks", ".husky", ".git-hooks")

SPEC_DIALECT = "https://json-schema.org/draft/2020-12/schema"
