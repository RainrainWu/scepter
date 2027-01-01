---
paths:
  - "skills/*/references/**"
  - "agents/*/references/**"
  - "bots/_shared/references/**"
---

# References

A reference is one type, named `<type>__<topic>.md`, never with a `-guide` or `-template` suffix:

| Type | Holds |
|---|---|
| criteria | A table to look up, judge or rank against, such as description, where to look, severity and exceptions; only this type uses tables |
| method | Numbered steps, an agent's with the check before returning; only this type numbers steps |
| practice | Grouped items on doing the work well, each with its reason |
| communication | How the output's text reaches its reader: what each field or section says, tone, depth per audience and what stays out; never who receives it, where it goes or the structure its output spec holds |

- The frontmatter, if any, has no `name`.
- Split one over the line limit by topic or by the moment it is read, and link each part from where
  the whole was. Fold a short file into another of the same type read at the same moment.
- With two sections or more, end its opening with `Table of contents: A, B (B1, B2), C.`: its
  level-two headings in order, with their level-three headings. A heading holds no comma.
