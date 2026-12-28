# Review readiness

What a review adds to review-criteria.md, and the readiness of each change. Read it with those
criteria, before a review verdict.

Table of contents: Beyond the criteria, Readiness.

## Beyond the criteria

- Read the plan, then the diff, then the code around it, and go through every rule before ranking.
- The precedent of a consistency finding: a convention stated in the repository's instructions or
  your memory first, else the nearest modules.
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
