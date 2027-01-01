"""The thresholds and fixed values .claude/rules/ and CLAUDE.md set. Change them here when those change."""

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
MEMORY_FOLDER = "agent-memory"  # under the work home, a folder per agent
MEMORY_INDEX = "MEMORY.md"
MEMORY_FILE_LIMIT = 150  # lines, the index included: Claude Code loads only its first 200
MEMORY_LIFETIMES = {"Temporary": 14, "Fact": 30, "Decision": 60, "Closed": 90}  # days from confirmed to due
HOME_PLACEHOLDER = "{{CLAUDE_WORK_HOME}}"
AGENT_LINK_PREFIX = f"{HOME_PLACEHOLDER}/agents/"
CRITERIA_FILE = "review-criteria.md"
FINDINGS_FILE = "findings.schema.json"
IMPORTED_FILES = (
    CRITERIA_FILE,
    FINDINGS_FILE,
)  # installed from touchstone beside each agent definition that links them
CRITERIA_SELECTION = CriteriaSelection(include=("baseline", "web-service", "event-driven", "deployment"))
HOOK_DIRECTORIES = (".githooks", ".husky", ".git-hooks")

SPEC_DIALECT = "https://json-schema.org/draft/2020-12/schema"
