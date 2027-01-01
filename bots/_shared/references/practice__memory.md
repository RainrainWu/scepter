# Bot memory

What a bot's memory holds, and how to write it. Read this before writing to memory, with "Shared
memory rules" in agents/_shared/working-rules.md, which hold for a bot too.

Table of contents: Files, Kinds, Orca's Tidy-up, Colleague files.

## Files

- `MEMORY.md` is the index, and the files sit side by side in `memory/`, named in at most 40
  lowercase letters, digits and hyphens, because Orca's Tidy-up files notes only under such names.
  An index line starts with the link: `- [memory/<file>](memory/<file>): …`.
- Every bot keeps `settings.md`, the Decisions the owner made for it (times and time zone, lists,
  noise, destinations, paths), changed only on the owner's word, and `progress.md`. The SOUL names
  the files it adds.

## Kinds

- A bot's files hold two more kinds than an agent's:
  - Colleague: what a colleague file says.
  - Progress: where the last run of a schedule or a meeting series stopped. One entry each, only
    what the next run needs, overwritten by it and never due.

## Orca's Tidy-up

Every night Orca's Tidy-up also writes to `MEMORY.md` (workarounds for Orca as of 2027-01):
- It adds dated lines, and never takes out a line without a date. So write index lines without one,
  and work each line it added into the file it belongs to.
- Remove a line only with `orca bot memory forget --fact '<its words>'`, because Orca puts back one
  removed any other way.
- Leave `memory/archive.md` to Orca, which reads it to keep retired facts from returning.

## Colleague files

One file per colleague, `memory/colleague-<name>.md`, so that a skill can tell what to check first
or what a discussion needs. Every section is of kind Colleague.
- Write only the sections your SOUL names. Umbrella and Breeze read the other's file in its home
  folder when a task needs it, and never copy it, because copies drift apart.
- Take `Reviews` from pull requests, what /peer-pulse stores from its runs, and `Trust level` and
  `Working together` from the owner's word. Gather nothing else on your own.
- Write what the person did at work, with its date, its project and its link, or "from the owner",
  because something seen in one project says nothing about another.
- Delete a file once 90 days pass with nothing added, unless it holds something from the owner.
