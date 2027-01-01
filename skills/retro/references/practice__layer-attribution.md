# retro layer attribution

How to decide which layer a problem belongs to. Read this before attributing patterns to layers.

Table of contents: Layers, Choosing the layer, Examples.

## Layers

- Tool: a check that decides the matter without judgment, such as a lint rule, a type, a test, a
  CI gate, or a rule in scepter's scripts/harness/entities/rules/.
- SOUL: scope, decision rights, escalation conditions and routing.
- Skill: the task contract and its gates.
- Agent: the domain principles in an agent's references.
- Review criteria: the rules, signals and way of judging in touchstone, which this repository only
  loads.
- Memory: wrong or stale facts.
- Tool permissions: what the bot or an agent may run.
- The owner's own process: how and when the owner answers, reviews and approves.

## Choosing the layer

Rules, skills and prompts hold only what no tool can decide, so SKILL.md's heuristic asks about a
tool first. Otherwise, fix the problem in the lowest layer that fully explains it. From lowest
to highest: memory, review criteria, agent, skill, SOUL. Tool permissions and the owner's process
are never changed by a proposal; findings there become feedback for the owner.

## Examples

- Tool: the same review comment recurs across pull requests → a lint rule or test in that
  repository, so it is caught before review.
- Tool: proposals keep breaking a CLAUDE.md or .claude/rules/ rule that a script could decide → a
  rule in scepter's scripts/harness/entities/rules/.
- SOUL: events of one kind keep reaching the wrong skill → the routing in the SOUL.
- Skill: a skill keeps running without an input it needs, because no gate stops it → the skill's
  gates.
- Review criteria: a review never found a problem → a signal for the rule that covers it, or a rule
  when none does.
- Review criteria: a review dismissed a real problem as touchstone's judging says to → that step.
- Agent: a review dismissed or misread a problem against what touchstone says → the agent's review
  reference.
- Skill: a review found a problem but gave it the wrong label → /pr-review's labels.
- Memory: reports keep naming a team that was renamed → a stale fact in memory.
- Tool permissions: a run fails because a tool is not allowed → feedback for the owner.
- The owner's process: approvals keep arriving after the deadline they gate → feedback for the
  owner.
