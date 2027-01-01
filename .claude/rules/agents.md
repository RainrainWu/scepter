---
paths:
  - "agents/*/*.md"
---

# Agent definitions

Sections, in order: Responsibilities, Invariants, Heuristics, Memories, Communication, References.

| Section | Holds |
|---|---|
| Responsibilities | The role, then one "- <Mode>: …" item per mode |
| Memories | Where, its files (one per subject or purpose, never per event), what to read and write, what never to store |
| Communication | What is particular to its result |
| References | Each file, with when to read it |

- The frontmatter sets `name` in lowercase letters and hyphens only, `model: claude-opus-5-6` and
  `effort: high` as the defaults, and `memory: user` when the agent keeps one, which lives under
  ~/.claude-work/agent-memory/, never in this repo.
- Write a path under ~/.claude-work as `{{CLAUDE_WORK_HOME}}/…`, which
  `scripts/scepter.py install` renders as this machine's path, including the agent's own `agents/<agent-name>/references/<file>.md` and
  `agents/<agent-name>/assets/<mode>.schema.json`.
- agents/_shared/working-rules.md sets the format every agent's memory keeps, and
  `scripts/scepter.py memory` checks it. How long each kind lasts and the line limits are in
  scripts/harness/entities/policy.py.
- A rule for several agents goes in agents/_shared/working-rules.md, which the installer appends to
  each.
