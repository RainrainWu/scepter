---
paths:
  - "agents/**"
---

# Agents

An agent definition, agents/<agent-name>/<agent-name>.md, holds these sections in order, at most 65
lines. Everything else goes in its references/.

| Section | Holds |
|---|---|
| Responsibilities | The role, then one "- <Mode>: …" item per mode |
| Invariants, Heuristics | As skills-and-agents.md says |
| Memories | Where, topic files (one per area), what to read and write, what never to store |
| Communication | What is particular to its result |
| References | Each file, with when to read it |

- `name` uses lowercase letters and hyphens only. Every agent sets `model: claude-opus-5-6` and
  `effort: high` as its default; the step that calls it can override both.
- Write every path under ~/.claude-work as `{{CLAUDE_WORK_HOME}}/…`, never a literal home folder:
  scripts/install.py renders it as this machine's path. Link references as
  `{{CLAUDE_WORK_HOME}}/agents/<agent-name>/references/<file>.md`, and the result of each mode as
  `{{CLAUDE_WORK_HOME}}/agents/<agent-name>/assets/<mode>.schema.json`.
- Memory, when used, is `memory: user` and lives under ~/.claude-work/agent-memory/, never in this
  repo.
- A rule for several agents goes in agents/_shared/working-rules.md, which the installer appends to
  each; a rule for one goes in its own files.
