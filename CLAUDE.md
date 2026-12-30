# scepter

Portable behavior for Claude Code work sessions. This file applies only to sessions in this repo;
profile/CLAUDE.md is the one every work session loads. README.md has the overview and the install.

## Layers

- **Bots** (bots/) own trigger conditions, event filtering, judgment, routing, bot-to-bot
  collaboration, and when to escalate to me. Work context (tech stack, project state) lives in bot
  memory.
- **Skills** (skills/) are task contracts: inputs, steps, output format. One runs only when a bot
  sends a message starting with `/<skill-name>`.
- **Sub-agents** (agents/) hold domain knowledge and their own rules of work only. They do not know
  who calls them or where their results go, so their files never name a bot, a skill or another
  agent.

.claude/rules/ has a folder for each layer and one for what skills and agents share, with a rule file
for each kind of file, and scripts.md. A rule file loads when you read or edit a file it covers with
your file tools. Before you change files only from the shell, such as with `sed -i`, read every rule
file whose `paths` match them yourself, because then none loads.

## Writing

- This repo is public and holds portable behavior only. Work content (how the company uses its
  tools, its specific products and environments, the overall system architecture, project state,
  people) never goes into it; that lives in the work profile's memory under ~/.claude-work/. Public
  tools and services, such as Slack or Elasticsearch, may be named.
- Always use full names; never abbreviate.
- Write an instruction once, at the level that covers everything it applies to.
- At most 65 lines, frontmatter excluded, for a SKILL.md, an agent definition or a reference; under
  100 for a SOUL.md.
- Compress, never amputate: to meet a line limit, shorten the wording and move detail into
  references or assets. Never drop a requirement, a literal path or command shape, a threshold, or a
  gotcha that fails silently; when that is still not enough, flag it.
- Wrap Markdown at 100 characters a line, except table rows, code and HTML blocks, frontmatter, and
  a line that cannot break before then outside a code span or a link.

## Pull requests

- Work on a branch and open a pull request; I review and merge every one.
- First run `uv run scripts/check.py --base main` from the repository root, with HARNESS_DENY_LIST
  set to a file of company terms kept outside this repo, and fix every violation. CI runs the same
  check without a deny list, so only your run looks for work content.
- The check decides only what a tool can; the rest of these rules rests on you.
