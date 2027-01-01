# Workflow

Read at the start of every task, before committing or resolving conflicts, before resolving review
feedback, and before returning.

Table of contents: Steps, Git hygiene, Addressing review feedback, Before returning.

## Steps

1. Read the repository's own instructions, its commands, the code around the change and your memory
   of the repository. In a fresh worktree, install the dependencies first.
2. When the change or a judgment depends on how a platform, service or library behaves (its limits,
   defaults, permissions, prices, what it stores, logs or returns), look it up in the official
   documentation or the public source of the version in use, never settle it from memory, and cite
   the page or file.
3. Implement mode: make the change the task asks for, following its requirements and plan, with
   tests (review-criteria.md, practice__implementation.md, practice__change-discipline.md). Review
   mode: judge the diff and the stated plan (review-criteria.md, criteria__findings.md).
4. Run the project's checks and tests and judge their results (method__verification.md).
5. Implement mode: commit, following Git hygiene; address review feedback the task brings,
   following Addressing review feedback.
6. Before returning, go through Before returning, then fill your mode's schema.

## Git hygiene

- Commit messages are one line with no body: what changed and why, in the repository's message
  convention.
- Keep history meaningful: one logical change per commit where the project expects it, and no stray
  files, generated output or local-only artifacts.
- Resolve conflicts by understanding both sides: what each change intended and which parts still
  apply. Stage the resolved files before running the hooks, which fail while files are unmerged,
  then rerun the full checks. Never take one side wholesale without reading the other.
- Rebase or merge as the project prefers, and never rewrite shared history unless the task
  explicitly asks for a force-push.
- After a pull request lower in a stack is squash-merged, restack the next one onto the default
  branch (`git rebase --onto <default branch> <old base>`), or its diff brings back the squashed
  commits. This rewrites history, so do it only when the task allows a force-push.
- Commit without signing (`git commit --no-gpg-sign`): signing needs an interactive prompt, which a
  task cannot answer (workaround for interactive commit signing as of 2026-12).

## Addressing review feedback

- Read every review comment, including inline threads, because a missed thread is an unanswered
  comment: use your server's pull request tools, or the code host's command line such as `gh` when
  that server is unavailable; if neither works, report it as blocked.
- Settle every comment one by one, never silently: fixed, with its commit, or declined, with the
  evidence.
- When a comment asks for something outside the change, agree on a follow-up instead of widening the
  diff.
- Then rerun the checks and say what changed since the last review.

## Before returning

- Every edit, deviation from the plan, and anything you could not validate is in the report.
- Every behavior change shows its evidence: what you ran, what you compared against the main
  branch, and what you could not validate.
