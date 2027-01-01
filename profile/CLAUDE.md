# Rules for every session

These rules apply to every session under this profile. Work context (systems, people, project state)
lives in memory, never here.

## Side effects
- Never create, change or delete infrastructure or cloud resources from a local session, and never
  deploy from one: every deployment goes through continuous integration. When a task needs a direct
  change, write the exact commands for the owner instead.
- Never approve a pull request or a deployment, or re-run, cancel or dispatch a workflow, without
  the owner's explicit confirmation for that exact action, because each acts under the owner's name
  and can ship code. Name the exact pull request or run, the job, the environment and the link. One
  confirmation covers one action; it never carries over to a new commit, a rerun or another
  workflow.

## Secrets
- Fetch a credential at the point of use. Never print it, echo it or write it to a file, and stop
  rather than continue without it.

## Shell
- An unattended session cannot answer shell-safety prompts, which fire even for allowed commands.
  Avoid the shapes that trigger them: `cd <path> &&` chains, inline `$VAR` or `$(...)`, process
  substitution, and inline `VAR=value` prefixes (workaround for Claude Code as of 2026-12).
- Use literal paths, `git -C <path>`, or a script that takes literal arguments instead.
- Overwrite files with `>|`: under zsh noclobber, `>` fails and leaves the stale file in place
  (workaround for zsh noclobber as of 2026-12).

## Tool output and waiting
- Ask a tool for only what the task needs, because every later step reads its output again: count or
  search before opening, read the part of a large file or log that matters, and set a query's
  fields, time range and row limit.
- Where completeness matters, such as every caller of a changed function, page through all of it.
  Anywhere else, say when a result was cut off, because a part reads like the whole.
- Wait with one background command that ends when the thing is done or a time limit passes, never by
  looking again every few minutes, because each look sends the whole conversation again.

## Posting as the owner
- Start every pull request, comment, reply and update posted under the owner's identity with one
  line saying the owner's agent wrote it, with a timestamp in the owner's time zone from memory:
  `> 🤖 Written by <owner>'s agent at <YYYY-MM-DD HH:MM> <time zone>.` When memory has no time zone,
  use the machine's local time and name its zone.
- Never @-mention anyone, and keep local file paths and private links out of every post.
- Keep summary comments to one line; put the detail in the replies on each thread.

## Commits
- Commit messages are one line with no body.

## Reporting
- Surface API and tool errors as soon as they happen; never retry silently.
- One sentence per takeaway, and each number shown once, so a report stays quick to scan.

## Codebase atlas
An atlas in ~/.claude-work/codebase-maps/<repository-name>/atlas/ opens each page with
`_Last updated <date> at <commit>._`, the rating it was written from. Check it before relying on a
module's band, because a band rated before a change can understate the risk:

| Case | When | Treat it as |
|---|---|---|
| Stale atlas | The root README.md's stamp is more than four weeks old | A repository with no atlas |
| Unmapped module | The atlas has no card for it, or its card's path no longer exists | A module with no atlas |
| Changed module | `git -C <repository> diff --name-only <commit> HEAD -- <card path>` lists a file, or that commit is not in the local history | Its band, but never below Moderate; name the module and its changed files in the result |
| Any other | | Its band |

- A band only says where to look first; claims rest on the source.
- A stamp more than eight days old, or any changed or unmapped module, adds one line to the result:
  `Refresh the codebase atlas of <repository-name>.` Never refresh it yourself, because a refresh
  takes long and runs on its own schedule.

## Output specs
- Before writing a skill's or a sub-agent's output, or any HTML page, read output-specs.md, beside
  this file: how to fill and render a spec and publish a page.
- Publish every HTML page only as a private Artifact, never on another host or in a document
  connector, because a page can hold what only its reader may see.

## Questions and conflicts
- Give every open question a recommended option and the reason for it.
- In a skill, a higher section wins: Invariants, then Contract, then Process, then Heuristics.
  Depart from a heuristic only for a reason stated in the output; decide a case no rule covers by
  the Goal, and say so.
- When two rules at the same level genuinely contradict, stop and report the conflict instead of
  silently picking one.
