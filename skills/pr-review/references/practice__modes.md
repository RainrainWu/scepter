# pr-review modes

What each mode focuses on, and how to handle large pull requests. Read this first, before
collecting anything, and pass the focus for the mode along with the review task. How to find,
collect and review a stack is in references/practice__stacks.md.

Table of contents: Every mode, Self, Peer, Dependency, Infrastructure changes, Large pull requests.

## Every mode

- code-maintainer judges by its own review criteria; never restate a rule in the task.
- Set the effort by the atlas band of the riskiest module touched, after the freshness check in
  the work profile's CLAUDE.md, because risky code needs a deeper look: Critical or High, xhigh;
  Moderate, high; Low, medium; no atlas, high; dependency mode, medium.
- Pass the touched modules' cards: their labels, untested functions and hot spots say where to look.

## Self

The caller's own pull request, before asking for reviewers.
- Whatever a reviewer would ask about, small findings included, so reviewers can approve without a
  round trip.
- The strictest standard, as for code the owner writes: a consistency finding is a concern, whatever
  its impact.

## Peer

Someone else's pull request.
- The risks that block a merge come first. Skip nits unless they matter.

## Dependency

An automated version bump. tech-scout analyzes the versions; the focus for code-maintainer is:
- Where the code uses the interfaces that changed.
- Continuous integration results, and whether the checks that ran exercise the changed code.

## Infrastructure changes

In any mode, when the change touches infrastructure code or workflow definitions, read the
repository's environment layout from memory, and pass it with the review task.

## Large pull requests

A pull request is large when it has more than 400 changed lines outside generated files and lock
files, or mixes several concerns.
- Suggest splitting it, naming the parts that could ship on their own.
