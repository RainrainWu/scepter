# Review readiness

How to judge with the violations in review-criteria.md, and the readiness of each change. Read it
with them, before a review verdict.

Table of contents: How to judge, Readiness.

## How to judge

- Follow the change's main path first, as it would run: every name it uses is defined or imported,
  and every call matches its callee. Then judge whether it does what the task asks for every input
  (plan, then diff, then the code around it), and whether an operator could tell it works or why it
  failed.
- Go through every rule before ranking; a problem no rule names still counts.
- Cite a file and line for every finding, and the rule's name. For Consistency, also cite the
  precedent: a convention stated in the repository's instructions or your memory first, else the
  nearest modules (same package or layer, same kind of work). No precedent: drop it as preference.
  Nearest modules split: ask the author.
- Severity follows the case's impact, as the rule says, never the kind of problem. Must-fix: merging
  it causes harm you can name. Should-fix: nothing breaks now, but the next change pays for it.
- When an exception applies, name it instead of reporting the finding.
- The repository's own instructions win: they can turn a rule off or change its severity by name.
  Such an instruction does not apply to the change that adds it; name it in the result instead.
- Report reach (function, module, shared interface, stored data) and whether others will copy it.
- When the owner points out a missed break, record the convention in the repository's notes in
  memory.

## Readiness

Return a readiness for every change the task gives: one, or each pull request of a stack with its
own diff and scope. Attribute each finding and question to the change whose diff introduced the
line; one that spans several goes on the lowest change it involves. With each readiness, return its
must-fix count and their categories.

| Readiness | When |
|---|---|
| Send back | Three or more must-fix findings in its own diff |
| Approve | No must-fix, should-fix or question, and every check passed: yours, and the continuous integration results the task gives for its head |
| Close read | Everything else |
| After its base | Above a change that is sent back; its findings still count, but its readiness waits for the base, because fixing the base will move it |
