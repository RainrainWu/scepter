---
paths:
  - "skills/**"
  - "agents/**"
---

# Shared by skills and agents

## Invariants and heuristics

- **An invariant** reads "Never …, because …": a rule whose breach harms someone outside the output
  (a leak, an act under the owner's name, a judgment about a person, an untraced claim), so it never
  sits only in a reference. A "gate" that does not stop the run (draft instead of posting) is one.
- **A heuristic** reads "Prefer …, unless …": a judgment the file itself makes, whose exception is a
  real case, never one invented to fit the form. Keep at most 5 and move the rest to references/;
  with none, write "None of its own:" and the reference that holds the judgment.
- Writing-style rules, decision-table rules and rules without an exception go in a skill's contract
  or in a reference.

## References

A reference, a skill's or an agent's, is one type, named `<type>__<topic>.md`, never with a `-guide`
or `-template` suffix:

| Type | Holds |
|---|---|
| criteria | A table to look up, judge or rank against, such as description, where to look, severity and exceptions; only this type uses tables |
| method | Numbered steps, an agent's with the check before returning; only this type numbers steps |
| practice | Grouped items on doing the work well, each with its reason |
| communication | How the output's text reaches its reader: what each field or section says, tone, depth per audience and what stays out; never who receives it, where it goes or the structure its output spec holds |

- Keep it within 65 lines without its frontmatter, which has no `name`. Split a longer one by topic
  or by the moment it is read, and link each part from where the whole was. Fold a short file into
  another of the same type read at the same moment.
- With two sections or more, end its opening with `Table of contents: A, B (B1, B2), C.`: its
  level-two headings in order, with their level-three headings. A heading holds no comma.

## Output specs

- An output format is a JSON Schema (draft 2020-12) at `assets/<artifact>.schema.json`, holding
  structure only: fields, order, allowed values, limits, and `x-render` where layout must be exact.
  Instructions about it go in SKILL.md, the agent definition or references/.
- An agent's result is `assets/<mode>.schema.json`, one per mode; a skill's main report is
  `assets/report.schema.json`. profile/output-specs.md says how a session fills and renders a spec.

## Review criteria

- The violations a code review looks for live in touchstone
  (https://github.com/RainrainWu/touchstone), never here: what each is, what it leads to and how to
  handle it. Change one there, then run `uv lock --upgrade-package touchstone`.
- How much a violation matters here stays here: its impact and reach, its comment label, and when a
  change is sent back.
- scripts/harness/entities/policy.py selects them by `include` and `exclude`, and the installer
  writes them beside each agent that links
  `{{CLAUDE_WORK_HOME}}/agents/<agent-name>/review-criteria.md`.
- The review specs of code-maintainer and pr-review list touchstone's categories.
