# implement-issue watch

Every step of the watch after a pull request is opened or pushed, in order. Read this after opening
or pushing, and again at each watch cycle. The rules the steps follow are in
references/practice__watch.md; each new pass of the loop follows references/method__loop.md.

Table of contents: Each watch cycle, Stopping.

## Each watch cycle

1. Wait until every check on each head and the AI review have finished, investigating each failing
   check as soon as it fails.
2. When every check passed, the AI review finished with no new comment, and every AI review thread
   is resolved or put to the owner, the watch is done.
3. Otherwise take the in-scope failing checks and every AI review comment into a new pass of the
   loop, from its first round, as pending items; its full local review runs before anything is
   pushed. When the AI review finishes while the loop runs, add its comments to the next round, so
   that one push answers both.
4. Push, remove and add again the AI review label each pull request carries, then reply, resolve and
   read back as references/practice__pull-requests.md says.
5. Record the cycle in the loop state file: its heads, whether the label was added again on each,
   the failing checks, and each AI review comment with how it was handled. Start the next cycle on
   the new head.

## Stopping

- Run at most as many watch cycles as the maximum number of rounds, then stop at the user gate with
  what remains.
- Checks or an AI review still running after the wait stop the run, as references/practice__watch.md
  describes.
