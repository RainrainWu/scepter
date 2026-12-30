---
paths:
  - "bots/**"
---

# SOUL.md

- bots/<bot-name>/SOUL.md is the source of truth. Change a SOUL only in this repo; never edit a
  bot's local copy.
- Sections, in order: Scope, Peer, Initiative, Delivery, Iteration.
- A rule for every bot goes in bots/_shared/collaboration.md, appended to each SOUL. It holds the
  sync, so this repo ships no sync scripts or git hooks.
- Both install unrendered, so name a file, such as the work profile's CLAUDE.md, instead of writing
  a path that names a home folder.
