---
paths:
  - "skills/*/SKILL.md"
---

# Skill definitions (SKILL.md)

Sections, in order: Goal, Invariants, Contract, Process, Heuristics, References.

| Section | Holds |
|---|---|
| Goal | At most 3 lines: the outcome, for whom, and which error is worse |
| Contract | Paragraphs `Inputs`, an optional `Scope` for what is in or out, `Output` and `User gates`, covering every mode |
| Process | Only steps whose order matters; a sub-list per mode. A step inside one is spelled out in a method |
| References | Each file by its path from the skill root, with when to read it; links stay one level deep |

- The frontmatter sets `disable-model-invocation: true`, and `effort` for the skill's own steps.
- How a sub-agent does its part (its rules, its order of work) goes in the reference sent to it, not
  in the skill's step, and that reference stays whole even where it repeats an invariant.
- At the line limit, cut detail a reference already holds and fold steps every mode shares, never
  the Goal or the invariants.
- A new skill or mode, or a change to the process, inputs, user gates, delegated agents or outputs,
  updates the skill's diagram in the same change, following docs/skills/README.md. Never link to a
  diagram.

## Effort and model of a delegated step

Every step that delegates names the sub-agent's effort ("one task at max effort"), or the reference
that sets it, which overrides the agent's default. Choose by the cost of a wrong answer:

| Effort | For |
|---|---|
| max | Incident judgments |
| xhigh | Architecture judgments and replacing a core tool |
| high | Gathering, rating, sizing an upgrade, evaluating a new item and routine reports |
| medium | Lookups |
| Set by the codebase atlas band of the riskiest module touched, through the skill's reference, never below medium | Code written or reviewed |

- A step that only gathers, lists or looks up, for a reader who checks the sourced result before
  acting, names Sonnet ("one task at high effort on Sonnet"). Steps that trace causes or decisions,
  assess, size, design, review, triage or write code keep the agent's model.
- Continuing an instance keeps the effort and model it started with.
