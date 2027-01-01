# pr-review stacks

In any mode, find the stack first and review it as one, so findings that span pull requests are not
split across separate reviews; verdict, comments and quality record stay per pull request. Read this
first, with references/practice__modes.md.

Table of contents: Finding the stack, Collecting each pull request, Reviewing it as one.

## Finding the stack

- A pull request is in a stack when its base branch is the head branch of another open pull request,
  or its head branch is the base of another. Follow both directions until no open pull request is
  left, whichever one the link named.
- Order the stack from the bottom (based on the default branch) to the top. A single pull request is
  a stack of one.

## Collecting each pull request

- Collect every pull request on its own: its diff against its base, description, ticket, threads,
  checks on its head, and changed files. Never take one pull request's description or ticket as
  another's.
- Set each pull request's scope from its own description, ticket and diff: what it claims to change
  and which files and lines it touches. A change outside that scope is a finding on that pull
  request, as is a claimed change it does not make.

## Reviewing it as one

- Give the review task every pull request's own diff and scope, and the whole stack's diff against
  the default branch as context only, so changes that only make sense together, or a later pull
  request that undoes an earlier one, are visible.
- Give it each pull request's checks. A finding that spans several pull requests is on the lowest
  one; the others mention it in the draft.
