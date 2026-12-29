# pr-review pending review

How to leave the comments in a pending review. Read this before the pending review, after choosing
the verdict with references/criteria__verdict.md.

Peer mode only. The owner reads the pending review and submits it; this skill never does.
- Before creating one, check whether the owner already has a pending review on the pull request:
  the code host allows one per reviewer (workaround for GitHub as of 2026-12). If one exists, add
  nothing and return the draft instead.
- Add each comment inline on its line, in one pending review under the owner's account, with no
  review body and no event: never approve, comment or request changes, and never submit.
- A finding on a line outside the diff goes in the draft under "Not placed inline".
- A drafted review body stays in the draft; the caller adds it only when it submits.
- Read the pending review back and record pass or fail for each comment. When a write fails or
  times out, read back before retrying, because it may have landed.
