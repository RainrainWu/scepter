# implement-issue loop

Every step of the implement and review loop, in order. Read this before the first round. The rules
the steps follow are in references/practice__loop.md; the watch after a pull request is opened or
pushed is in references/method__watch.md.

Table of contents: Before the first round, Each round, Stopping.

## Before the first round

1. Read the loop state file if it exists, and continue from it.
2. Read the atlas at ~/.claude-work/codebase-maps/<repository-name>/atlas/ when it exists, and check
   its freshness as the work profile's CLAUDE.md says. Start the implementation instance at the
   effort the band of the riskiest module the ticket or spec points to sets, because risky code
   needs a deeper look: Critical or High, high; Moderate, Low, no atlas or no such module, medium.
   It keeps that effort for the run; pass it those modules' cards, whose labels, untested functions
   and hot spots say where to look first.
3. When the pull request has merge conflicts, merge the base branch into the pull request branch
   yourself, never rebasing, and give the conflicts to the implementation instance as pending items.
4. With no approved design spec, ask the implementation instance, before it changes anything, to
   name the one to three decisions the change rests on, each with the alternatives it rejected and
   why, and the existing code it copies the pattern from. A decision with no precedent in the
   repository that is costly to reverse is a user gate; record the others in the loop state and the
   report.

## Each round

1. Implement: the implementation instance makes the change, or settles the last review's fix,
   raise and clarify items as step 5 says. It runs the project's checks, including the
   combined check that continuous integration runs, and commits its work with the commit messages
   references/communication__pull-requests.md sets. Tell it never to push.
2. After a round changes a lower branch of the stack, merge it into each branch above it, never
   rebasing.
3. Review: start a new review instance for the full local review, at the effort the band of the
   riskiest module in the round's diff sets, on the same scale, with those modules' cards. It
   returns a verdict and each pull request's findings, whose `handling` is fix, raise, check or
   clarify.
4. If the review instance edited anything, the round does not count: restore to the last commit
   every path `git status` shows changed since it, not only the files the review lists, because
   unlisted edits otherwise survive silently; then start a new review instance.
5. Decide: every fix, raise and clarify item starts another round, in which the implementation
   instance makes every fix; changes what a raise item names, or says why it stays, which you
   record in the loop state's decisions and the pull request's caveats; and answers each clarify
   item from the ticket, the design spec or the repository, in the code or the commit message. An
   item none of them settles is a key trade-off with no clear winner: a user gate. A break of a
   repository convention that cites its precedent counts as a fix item here, whatever its handling,
   because this change is the owner's own and holds the strictest standard. A check item starts no
   round, because only a person can confirm it: it goes in the pull request's caveats.
6. Record the round in the loop state file: the round number, each pull request's findings,
   the check results, the attempts on each failing check, and the decisions made.

## Stopping

- The loop passes only when the review leaves nothing to change: no pull request of the stack has a
  fix, raise or clarify item, every check passed, and the same combined check that
  continuous integration runs passes on every branch; one tool passing on its own is informational.
- Stop at the round limit. The limit counts the rounds of each pass through the loop, the first
  one or one a watch cycle starts; the history in the loop state file carries over to later runs.
- An out-of-scope failure, a check out of attempts, a check waiting on an approval, and checks or an
  AI review still running after the wait stop the run, as references/practice__loop.md and
  references/practice__watch.md describe.
- Keep working on everything an answer does not affect, then stop with every question for the
  owner at once, asked as references/communication__pull-requests.md says.
