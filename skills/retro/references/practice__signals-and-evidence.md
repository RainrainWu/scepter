# retro signals and evidence

Where to look, and what counts as evidence. Read this before collecting evidence.

Table of contents: Sources, Review misses, Evidence.

## Sources

- The bot's journal: closed items and their pull requests.
- The bot's work history and chats.
- Pull requests that were rejected or heavily reworked, and the human review comments on them.
- Continuous integration failures, and loops that did not converge.
- Escalations and the owner's answers to them.
- Hand-off records between bots.
- The owner's notes marked "retro:".
- The bot's retro-log.md in scepter, for accepted changes and their dates.

Use the bot's own read-only commands for items, work history and chats.

## Review misses

For a bot that runs /pr-review, compare each draft in the window with the comments people submitted
on that pull request and with what the owner said about the draft:

- **Never found:** a real problem that is in neither its findings nor its dismissed candidates.
- **Wrongly dismissed or labeled:** the draft holds it, but the owner overturned the reason or the
  label, or the author fixed it after someone else raised it.
- **Not a miss:** a matter of taste, a worry with no trigger you can name, a request beyond the
  change, or a line pushed after the review. Counting these would flood every later review.
- Record the problem and its link, never who raised it, because a retro judges the bot's work and
  not a colleague's.

## Evidence

- Evidence is a link or a record that shows the incident, not a summary of it.
