---
paths:
  - "agents/code-maintainer/**"
  - "skills/pr-review/**"
  - "scripts/harness/entities/policy.py"
---

# Review criteria

- The violations a code review looks for live in touchstone
  (https://github.com/RainrainWu/touchstone), never here: what each is, what it leads to, how to
  judge with it, how to handle it and the grades for when it does its harm. Change one there, then
  run `uv lock --upgrade-package touchstone`.
- How much a violation matters stays here: its impact and reach, the owner's preferences, its
  comment label, and when a change is sent back.
- scripts/harness/entities/policy.py selects them by `include` and `exclude_rules`, and the
  installer writes them to `review-criteria.md` beside each agent definition that links it.
- The installer also writes touchstone's form for a review, `findings.schema.json`. The review spec
  of code-maintainer refers to it and adds only what stays here; never copy its fields.
- The review specs of code-maintainer and pr-review list touchstone's categories.
