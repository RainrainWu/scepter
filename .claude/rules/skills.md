---
paths:
  - "skills/**"
  - "docs/skills/**"
---

# Skills

SKILL.md holds these sections in order, at most 65 lines. Documentation goes in references/ and
output specs in assets/.

| Section | Holds |
|---|---|
| Goal | At most 3 lines: the outcome, for whom, and which error is worse |
| Invariants | As skills-and-agents.md says |
| Contract | Paragraphs `Inputs`, an optional `Scope` for what is in or out, `Output` and `User gates`, covering every mode |
| Process | Only steps whose order matters; a sub-list per mode. A step inside one is spelled out in a method |
| Heuristics | As skills-and-agents.md says |
| References | Each file by its path from the skill root, with when to read it; links stay one level deep |

- The frontmatter sets `disable-model-invocation: true`.
- How a sub-agent does its part (its rules, its order of work) goes in the reference sent to it, not
  in the skill's step, and that reference stays whole even where it repeats an invariant.
- At the line limit, cut detail a reference already holds and fold steps every mode shares, never
  the Goal or the invariants.

## Effort and model

The frontmatter sets `effort` for the skill's own steps. Every step that delegates names the
sub-agent's effort ("one task at max effort"), or the reference that sets it, which overrides the
agent's default. Choose by the cost of a wrong answer:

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

## Diagrams

Every skill has an Archify workflow diagram per mode, shown in the root README; skills never link to
them. A change to a skill's process, inputs, user gates, delegated agents or outputs updates the
diagram's JSON and regenerates its SVG in the same change, following docs/skills/README.md; a new
skill or mode adds one.
