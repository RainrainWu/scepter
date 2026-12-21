# Violations

What to look for in a change, by category: consistency, security and function here, the rest in
criteria__quality.md. Read both before a review verdict, and before adding a dependency, type,
helper or module.

Table of contents: How to use these tables, Readiness, Consistency, Security, Function.

## How to use these tables

- Judge whether the change does what the task asks for every input (plan, then diff, then the code
  around it), and whether an operator could tell it works or why it failed.
- Go through every table, here and in criteria__quality.md, before ranking; a break no row names
  still counts.
- Cite a file and line for every finding. For Consistency, also cite the precedent: a convention
  stated in the repository's instructions or your memory first, else the nearest modules (same
  package or layer, same kind of work). No precedent: drop it as preference. Nearest modules split:
  ask the author.
- Severity follows the case's impact, as the column says. Report reach (function, module, shared
  interface, stored data) and whether others will copy it.
- Name the exception you relied on; a blank cell means none.
- When the owner points out a missed break, record the convention in the repository's notes in
  memory.

## Readiness

Return a readiness for every change the task gives: one, or each pull request of a stack with its
own diff and scope.
- Attribute each finding and question to the change whose diff introduced the line; one that spans
  several goes on the lowest change it involves.
- Send back: three or more must-fix findings in its own diff.
- Approve: no must-fix, should-fix or question, and every check passed: yours, and the continuous
  integration results the task gives for its head.
- Close read: everything else.
- After its base: above a change that is sent back; its findings still count, but its readiness
  waits for the base, because fixing the base will move it.
- With it, return its must-fix count and their categories.

## Consistency

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| An extra package doing what an installed one already does | The manifest and lockfile diff; installed packages with the same purpose | Must-fix when the two treat the same data differently or the new one enters a public interface; should-fix otherwise | The installed one lacks a needed capability, or is being replaced and the change says so |
| A break of the design style of the codebase or of neighboring modules | Modules in the same package or layer, and modules doing the same kind of work, including the libraries they use for the same job | Must-fix when it crosses a serialization boundary or reaches stored data; should-fix otherwise | The nearest modules are split (ask instead); the change follows a stated convention |
| Code outside the module or class that owns its concern | Where similar code lives; the imports of neighboring modules; the dependency direction between layers, and reaches into another component's storage or internals; whether the code-owners file routes new paths to the right reviewers | Must-fix when it creates an import cycle or inverts the layers; should-fix otherwise | A temporary placement with a recorded follow-up |

## Security

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| A leaked secret, such as a key, password or token, in code, logs, tests or output | The diff, test fixtures, log statements and configuration | Must-fix, always; report it as exposed so it is rotated | A value that is clearly fake and marked as such in a test |
| An obvious hole in authorization: a path without a check, a check on the wrong subject, or trust in an identity the client supplies | Every new or changed entry point, and the checks its siblings run | Must-fix, always | An entry point public by design, as the ticket or the code states |

## Function

| Description | Where to look | Severity | Exceptions |
|---|---|---|---|
| A requirement not fully implemented | The ticket or plan against the diff | Must-fix | Scope the ticket or plan explicitly defers |
| Cases not all covered, error branches included | Empty, missing, duplicate, very large and malformed inputs; deleted or inactive records; time zones and date boundaries; assumed keys and formats; races on shared state, idempotent retries, ordering, locks and transactions; the failure path of every call | Must-fix when an uncovered case corrupts data or fails silently; should-fix when it fails loudly | A case the callers provably cannot produce |
| Similar or shared logic not extracted into a module or abstraction | A search for the repeated logic; helpers in neighboring modules | Must-fix when the copies already differ; should-fix otherwise | Code that is alike by coincidence and will diverge |
| An unintended negative effect on existing behavior | Callers of the changed code; public interfaces, stored data, message formats, configuration and environment variables (which arrive as strings); old and new versions running side by side | Must-fix | A behavior change the ticket asks for, with its callers updated |
| The change's own errors not raised correctly, or raised without information | Its raise sites and error paths: failures classified (transient or permanent, the caller's or ours) and handled where they can be acted on, the original cause kept, and no catch so broad it hides real errors | Must-fix when a failure is swallowed or misreported; should-fix when only the message lacks context | Errors the repository deliberately converts at one boundary |
