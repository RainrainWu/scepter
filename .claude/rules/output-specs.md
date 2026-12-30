---
paths:
  - "skills/*/assets/**"
  - "agents/*/assets/**"
---

# Output specs

- An output spec is a JSON Schema (draft 2020-12) holding structure only: fields, order, allowed
  values, limits, and `x-render` where layout must be exact. Instructions about the output go in
  SKILL.md, the agent definition or references/.
- An agent has one per mode, `assets/<mode>.schema.json`. A skill's main report is
  `assets/report.schema.json`, and any other output `assets/<artifact>.schema.json`.
- profile/output-specs.md says how a session fills and renders one.
