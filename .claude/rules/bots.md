---
paths:
  - "bots/**"
---

# Bots

- bots/<bot-name>/SOUL.md is the source of truth. Change a SOUL only in this repo; never edit a
  bot's local copy.
- Sections, in order: Scope, Peer, Initiative, Delivery, Iteration.
- A rule for every bot goes in bots/_shared/collaboration.md, appended to each SOUL. It holds the
  sync, so this repo ships no sync scripts or git hooks.
- collaboration.md loads in every chat, so what a bot needs at one moment only goes in a reference in
  bots/_shared/references/, read from the clone. collaboration.md names it by its path and says when
  to read it, and keeps every "Never" that holds at any other moment too.
- The memory references set what every bot's memory holds and how it is reviewed; a SOUL names only
  the files and sections that bot adds. How long each kind lasts is in
  scripts/harness/entities/policy.py.
- Both install unrendered, so name a file, such as the work profile's CLAUDE.md, instead of writing
  a path that names a home folder.
