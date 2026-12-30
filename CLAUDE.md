This repo is undergoing a large-scale refactor. The target architecture below
is the single source of truth.

## Refactor approach
- Work directly on main.
- Existing files are obsolete. Ignore them or delete them; do not migrate,
  preserve, or reference them.
- Create every file at its target location as described below.

## Target structure
```
scepter/
├── .github/
│   ├── CODEOWNERS                 # The owner reviews every pull request
│   └── workflows/check.yml        # Runs scripts/check.py on every pull request and on main
├── CLAUDE.md                      # This file; applies only to sessions in this repo
├── README.md                      # Overview, architecture diagram, skill flowcharts
├── pyproject.toml, uv.lock        # The checker's dependencies and tool settings, locked for uv
├── docs/
│   ├── architecture.json          # Architecture diagram's Archify source
│   ├── architecture-dark.svg      # Architecture diagram, dark theme
│   └── skills/                    # Skill flowcharts, for humans only (see its README.md)
│       └── <skill-name>/<mode>.json, <mode>.svg  # Archify source and its dark export
├── scripts/
│   ├── check.py                   # Entry point: checks the rules below that a tool can decide
│   ├── install.py                 # Entry point: links profile and each skill to ~/.claude-work,
│   │                              # renders agents, writes touchstone's review criteria;
│   │                              # --link-into <folder> also links each skill and agent there;
│   │                              # run with uv from the repository root
│   ├── harness/                   # Clean Architecture's rings: entities (rules/ holds pure
│   │                              # functions), use_cases, adapters, entrypoints; imports point
│   │                              # inward and are absolute (harness.<layer>.<module>); every
│   │                              # model is a strict, frozen Pydantic model
│   └── tests/                     # pytest: rules on in-memory snapshots; adapters, command
│                                  # lines and the installer on temporary folders
├── profile/
│   ├── CLAUDE.md                  # → ~/.claude-work/CLAUDE.md; rules for every session
│   └── output-specs.md            # → ~/.claude-work/output-specs.md; read when writing an output
├── skills/<skill-name>/
│   ├── SKILL.md                   # Goal, invariants, contract, process, heuristics, references
│   ├── references/                # <type>__<topic>.md: criteria, method, practice, communication
│   └── assets/                    # Output specs: <artifact>.schema.json
├── agents/
│   ├── _shared/working-rules.md   # Rules every agent shares, appended to each on install
│   └── <agent-name>/
│       ├── <agent-name>.md        # Responsibilities, invariants, heuristics,
│       │                          # memories, communication, references
│       ├── references/            # <type>__<topic>.md; no `name` field
│       └── assets/                # Output specs: <mode>.schema.json
└── bots/
    ├── _shared/collaboration.md   # Shared bot rules, appended to every SOUL.md
    └── <bot-name>/                # SOUL.md, retro-log.md
```

## Layer responsibilities
- Bots own trigger conditions, event filtering, judgment, routing,
  bot-to-bot collaboration, and when to escalate to me. Work context
  (tech stack, project state) lives in bot memory.
- Skills are task contracts: inputs, steps, output format. Every skill sets
  `disable-model-invocation: true` and runs only when a bot sends a message
  starting with `/<skill-name>`.
- Sub-agents hold domain knowledge and their own rules of work only. They do not
  know who calls them or where their results go. Never mention any bot, skill,
  or other agent by name in sub-agent files.

## Rules

### Writing
- Always use full names; never abbreviate. Agent `name` uses lowercase letters and hyphens only.
- Write an instruction once, at the level that covers everything it applies to: a rule for several
  agents in agents/_shared/working-rules.md, one for a single agent or skill in its own files.
- Compress, never amputate: to meet a line limit, shorten the wording and move detail into
  references or assets. Never drop a requirement, a literal path or command shape, a threshold, or a
  gotcha that fails silently; when that is still not enough, flag it.
- Wrap Markdown at 100 characters a line. A table row, a code block, an HTML block and the
  frontmatter may run longer, and so may a line that cannot break before its 100th character outside
  a code span or a link.
- Outside skills, reference other files by expanded absolute paths, never one that names a home
  folder: agent definitions use `{{CLAUDE_WORK_HOME}}`, which scripts/install.py renders as this
  machine's path, and files installed unrendered (SOUL.md, collaboration.md) name the file instead,
  such as the work profile's CLAUDE.md.

### Work content
- This repo holds portable behavior only. Work content (how the company uses its tools, its specific
  products and environments, the overall system architecture, project state, people) never goes into
  this repo; it lives in the work profile's memory under ~/.claude-work/.
- Public tools and services (for example CloudWatch, Elasticsearch, Slack, Notion, Baseten) may be
  named.

### Bots
- bots/<bot-name>/SOUL.md is the source of truth. Change a SOUL only in this repo; never edit a
  bot's local copy.
- SOUL.md has five sections: Scope, Peer, Initiative, Delivery, Iteration. Keep it under 100 lines.

### Agents
An agent definition holds these sections in order, at most 65 lines; everything else goes in
references/:

| Section | Holds |
|---|---|
| Responsibilities | The role, then one "- <Mode>: …" item per mode |
| Invariants, Heuristics | As a skill's, below |
| Memories | Where, topic files, what to read and write, what never to store |
| Communication | What is particular to its result |
| References | Each file, with when to read it |

- Link references/<file>.md and one assets/<mode>.schema.json per mode as
  `{{CLAUDE_WORK_HOME}}/agents/<agent-name>/…`.
- Memory, when used, is `memory: user` and lives under ~/.claude-work/agent-memory/, never in this
  repo.
- Every agent sets `model: claude-opus-5-6` and `effort: high` as its default.

### Skills
SKILL.md holds these sections in order, at most 65 lines; documentation goes in references/ and
output specs in assets/:

| Section | Holds |
|---|---|
| Goal | At most 3 lines: the outcome, for whom, and which error is worse |
| Invariants | "Never …, because …": a rule whose breach harms someone outside the output (a leak, an act under the owner's name, a judgment about a person, an untraced claim), so it never sits only in a reference. A "gate" that does not stop the run (draft instead of posting) is one |
| Contract | Paragraphs `Inputs`, an optional `Scope` for what is in or out, `Output` and `User gates`, covering every mode |
| Process | Only steps whose order matters; a sub-list per mode. A step inside one is spelled out in a method |
| Heuristics | At most 5, "Prefer …, unless …": a judgment the skill itself makes, whose exception is a real case, never one invented to fit the form. The rest go in references/; with none, "None of its own:" and the reference that holds the judgment |
| References | Each file by its path from the skill root, with when to read it; links stay one level deep |

- Writing-style rules, decision-table rules and rules without an exception go in the contract or a
  reference.
- How a sub-agent does its part (its rules, its order of work) goes in the reference sent to it, not
  in the skill's step, and that reference stays whole even where it repeats an invariant.
- At the line limit, cut detail a reference already holds and fold steps every mode shares, never
  the Goal or the invariants.

### Effort and model
Every skill sets `effort` in its frontmatter for its own steps. Every step that delegates names the
sub-agent's effort ("one task at max effort"), or the reference that sets it, which overrides the
agent's default. Choose by the cost of a wrong answer:

| Effort | For |
|---|---|
| max | Incident judgments |
| xhigh | Architecture judgments and replacing a core tool |
| high | Gathering, rating, sizing an upgrade, evaluating a new item and routine reports |
| medium | Lookups |
| Set by the codebase atlas band of the riskiest module touched, through the skill's reference, never below medium | Code written or reviewed |

- A step that only gathers, lists or looks up, for a reader who checks the sourced result before
  acting, names Sonnet ("one task at high effort on Sonnet"). Steps that trace causes or decisions,
  assess, size, design, review, triage or write code keep the agent's model.
- Continuing an instance keeps the effort and model it started with.

### References
A reference, a skill's or an agent's, is one type, named `<type>__<topic>.md`, never with a `-guide`
or `-template` suffix:

| Type | Holds |
|---|---|
| criteria | A table to look up, judge or rank against, such as description, where to look, severity and exceptions; only this type uses tables |
| method | Numbered steps, an agent's with the check before returning; only this type numbers steps |
| practice | Grouped items on doing the work well, each with its reason |
| communication | How the output's text reaches its reader: what each field or section says, tone, depth per audience and what stays out; never who receives it, where it goes or the structure its output spec holds |

- Keep it within 65 lines without its frontmatter; split a longer one by topic or by the moment it
  is read, and link each part from where the whole was. Fold a short file into another of the same
  type read at the same moment.
- With two sections or more, end its opening with `Table of contents: A, B (B1, B2), C.`: its
  level-two headings in order, with their level-three headings. A heading holds no comma.

### Review criteria
- The violations a code review looks for live in touchstone
  (https://github.com/RainrainWu/touchstone), never here: what each is, what it leads to and how to
  handle it. Change one there, then run `uv lock --upgrade-package touchstone`.
- How much a violation matters here stays here: its impact and reach, its comment label, and when a
  change is sent back.
- scripts/harness/entities/policy.py selects them by `include` and `exclude`, and the installer
  writes them beside each agent that links
  `{{CLAUDE_WORK_HOME}}/agents/<agent-name>/review-criteria.md`.
- The review specs of code-maintainer and pr-review list touchstone's categories.

### Output specs
- An output format is a JSON Schema (draft 2020-12) at `assets/<artifact>.schema.json`, holding
  structure only: fields, order, allowed values, limits, and `x-render` where layout must be exact.
  Instructions about it go in SKILL.md, the agent definition or references/.
- An agent's result is `assets/<mode>.schema.json`, one per mode; a skill's main report is
  `assets/report.schema.json`. profile/output-specs.md says how a session fills and renders a spec.

### Diagrams
- Every skill has an Archify workflow diagram per mode, in a collapsible section of the root README,
  following docs/skills/README.md, which has the command that installs Archify, required to maintain
  this repo.
- Any change to a skill's process, inputs, user gates, delegated agents or outputs updates the
  diagram's JSON and regenerates its SVG in the same change; a new skill or mode adds one. Skills
  never link to their diagrams.

### Checks and code
- Before opening a pull request, run `uv run scripts/check.py --base main` from the repository root
  and fix every violation it prints. Set HARNESS_DENY_LIST to a file of company terms kept outside
  this repository, so it also scans for work content.
- Every rule a tool can decide is checked there; add a new check as a pure function in
  scripts/harness/entities/rules/ with a test in scripts/tests/, never as a separate script. The
  rules it cannot check still rest on this file.
- Code under scripts/ passes `uv run pytest`, `uv run ruff check`, `uv run ruff format --check` and
  `uv run ty check` (every function annotated; tests need no annotations), from the repository root,
  as CI does. Every bug fix there comes with a test that fails without it.
- Functions and methods never start with an underscore, and a docstring is one line.
- Prefer a mainstream package to hand-written parsing; add it with `uv add`, so uv.lock pins it.
  Only adapters/ may import one, except Pydantic, which every layer's models use; the layer check
  enforces it.

## Roster
- Bots (created): Umbrella, Breeze, Shizuku
- Skills (created): tool-watch, tech-discovery, peer-pulse, wrap-up-cycle, meeting-prep,
  diagnose-anomaly, pr-review, refine-rfc, plan-issue, implement-issue, codebase-atlas,
  decision-brief, retro
- Sub-agents (created): secretary, code-maintainer, architect, anomaly-investigator, tech-scout

## Settled decisions
- Sub-agents keeps area knowledge in its own memory: one topic file per area, with MEMORY.md as the
  index.
- One sync, one commit: Umbrella syncs the local clone, then every bot, installed skill and agent
  and every memory refresh follows that commit. A refresh keeps no old version. The steps live in
  bots/_shared/collaboration.md; no sync scripts or git hooks.
- CI runs the tests and scripts/check.py on every pull request and on main, as a required check. It
  sets no deny list, which counts as an empty one, so its work-content scan finds nothing; the real
  scan runs before a pull request is opened.
- secretary keeps a map of the issue tracker and current initiatives in its own memory, never
  observations about individuals.
- peer-pulse keeps work-context notes about a person only in the caller's memory: work facts only,
  dated, never judgments about the person.
