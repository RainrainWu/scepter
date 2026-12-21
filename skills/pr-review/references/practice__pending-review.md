# pr-review pending review and readiness

How to leave the comments in a pending review and keep each pull request's readiness. Read this
before the pending review, after labeling with references/criteria__comments.md.

Table of contents: Pending review, Readiness.

## Pending review

Peer mode only. The owner reads the pending review and submits it; this skill never does.
- Before creating one, check whether the owner already has a pending review on the pull request:
  the code host allows one per reviewer (workaround for GitHub as of 2026-12). If one exists, add
  nothing and return the draft instead.
- Add each comment inline on its line, in one pending review under the owner's account, with no
  review body and no event: never approve, comment or request changes, and never submit.
- A finding on a line outside the diff goes in the draft under "Not placed inline".
- A send-back review body stays in the draft (Readiness); the caller adds it only when it submits.
- Read the pending review back and record pass or fail for each comment. When a write fails or
  times out, read back before retrying, because it may have landed.

## Readiness

Peer mode, per pull request: the readiness code-maintainer returns, kept as it is; the skill never
sets or overrides it. Close read means the owner reads it, and the pending review waits for them.
- Send back: draft the review body: one line asking the author to address the concerns and request
  review again, then each concern in one line with its location, at most five. It critiques the
  code, never the author.
- After its base: no suggested action until the base is fixed (references/practice__stacks.md).

The caller puts send back and approve to the owner as one question per stack: apply the suggested
action (submit the pending review requesting changes with the drafted body, or approving), leave it
pending, or neither.

Each pull request also gets a quality record for the caller's memory: its author, link, date,
readiness, its must-fix count and their categories as code-maintainer returns them, and whether its
checks passed.
