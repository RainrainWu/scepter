# pr-review pending review

How to leave the comments in a pending review. Read this before the pending review, after choosing
the verdict with references/criteria__verdict.md.

Peer mode only, one per pull request.
- Before creating one, check whether the owner already has a pending review there: the code host
  allows one per reviewer (workaround for GitHub as of 2026-12). If so, add nothing.
- Add each comment inline on its line of its own pull request's diff, never of the whole stack's,
  under the owner's account, with no review body and no event, because an event submits it.
- A finding on a line outside the diff goes in the draft under "Not placed inline", and the drafted
  review body stays in the draft.
- Read the pending review back and record pass or fail for each comment. When a write fails or
  times out, read back before retrying, because it may have landed.
