# Review readiness

How to judge with the violations in review-criteria.md, and the readiness of each change. Read it
with them, before a review verdict.

Table of contents: How to judge, Readiness.

## How to judge

- Follow the change's main path first, as it would run: every name it uses is defined or imported,
  and every call matches its callee. Then judge whether it does what the task asks for every input
  (plan, then diff, then the code around it), and whether an operator could tell it works or why it
  failed.
- Go through every rule before ranking; a problem no rule covers still counts.
- A rule's description says what makes a violation, and a change is a set of facts, which can meet
  several rules at once. Report a rule when facts you can cite, each by file and line, meet its
  whole description; a convention can also come from your memory. When an exception applies, name it
  instead.
- Every rule met is a finding with its ID, once for each place it is met, and each counts. Never
  merge them.
- Take the handling from the rule's own column. For a problem no rule covers, name its consequence
  and choose. Must-fix: fix it before merging, because merging it causes harm you can name.
  Should-fix: fix it, now or in a follow-up, because the next change pays for it. Must-check: the
  change alone cannot tell, so its author confirms before merging; it is not a defect, so never
  claim that something fails.
- Say why each finding matters here: start from the rule's consequence, and name what it affects in
  this repository.
- The repository's own instructions win: they can turn a rule off or change its handling by ID.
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
| Approve | No must-fix, should-fix, must-check or question, and every check passed: yours, and the continuous integration results the task gives for its head |
| Close read | Everything else |
| After its base | Above a change that is sent back; its findings still count, but its readiness waits for the base, because fixing the base will move it |
