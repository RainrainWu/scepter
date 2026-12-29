# Review findings

How to judge with the violations in review-criteria.md, and how each finding is handled. Read it
with them, before a review verdict.

Table of contents: How to judge, Handling.

## How to judge

- Follow the change's main path first, as it would run: every name it uses is defined or imported,
  and every call matches its callee. Then judge whether it does what the task asks for every input
  (plan, then diff, then the code around it), and whether an operator could tell it works or why it
  failed.
- Go through every rule before ranking; a problem no rule covers still counts.
- A rule's elements say what makes a violation, and a change is a set of facts, which can meet
  several rules at once. Report a rule when facts you can cite, each by file and line, meet every
  one of its elements, and return each element with its fact; an element without a fact means no
  finding. A convention can also come from your memory. When an exception applies, name it instead.
- Every rule met is a finding with its ID, once for each place it is met, and each counts. Never
  merge them.
- Say why each finding matters here: start from the rule's consequence, and name what it affects in
  this repository.
- The repository's own instructions win: they can turn a rule off or change its handling by ID.
  Such an instruction does not apply to the change that adds it; name it in the result instead.
- Report reach (function, module, shared interface, stored data) and whether others will copy it.
- When the owner points out a missed break, record the convention in the repository's notes in
  memory.
- Attribute each finding and question to the change whose diff introduced the line, when the task
  gives several, such as a stack; one that spans several goes on the lowest change it involves.

## Handling

Take the handling from the rule's own column. For a problem no rule covers, name its consequence
and choose.

| Handling | When |
|---|---|
| Must-fix | Fix it before merging, because merging it causes harm you can name |
| Should-fix | Fix it, now or in a follow-up, because the next change pays for it |
| Must-check | The change alone cannot tell, so its author confirms before merging; it is not a defect, so never claim that something fails |

The verdict is pass when there is no must-fix, should-fix or question and every check passed, yours
and the continuous integration results the task gives; otherwise it is changes required.
