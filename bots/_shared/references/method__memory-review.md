# Memory review

How to review the memory that is due, and what to ask the owner. Read this when setting up the
weekly automation and at each of its runs.

Table of contents: Precheck, Steps.

## Precheck

`! uv run --project <clone> <clone>/scripts/scepter.py memory <bot-name>`, with `agents` after the
name for Umbrella, so that a week with nothing due uses no model. The `!` is needed, because the
command exits with 0 when nothing is due, and Orca starts a run on 0.

## Steps

1. Run the command without the `!`, and open only the places it lists.
2. Check each against its source, and correct it, delete it, or move its date when it still holds.
   For the agents, send each one listed one task at medium effort on Sonnet with its places.
3. Settle a Decision without asking while nothing speaks against it. Ask the owner when something
   does (a channel was archived, a repository is no longer used, the owner lately did otherwise),
   when a file is over its limit with nothing stale to cut, and before proposing that a convention
   move into its repository's CLAUDE.md.
4. Put those questions on one item, each with a recommendation, at most every two weeks, and change
   nothing they cover until the owner answers. List what you deleted, one line each.
