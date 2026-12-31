# Review findings

How to judge with the violations in review-criteria.md, and how each finding is handled. Read it
with them, before a review verdict.

Table of contents: How to judge, Handling.

## How to judge

- **Main path first:** follow the change as it would run: every name it uses is defined or imported,
  and every call matches its callee. Then judge whether it does what the task asks for every input
  it gets (plan, then diff, then the code around it), and whether an operator could tell it works or
  why it failed.
- **Every rule, element by element:** report a rule when facts you can cite, each by file and line
  or by the page that documents it, meet every one of its elements, and return each element with its
  fact and where to see it. A convention can also come from your memory. Look up a fact that is
  outside the repository before you drop the finding for it. An element without a fact means no
  finding, unless only the author's intent can give it (Clarify, below); when an exception applies,
  list it under `exceptions` instead. A problem no rule covers still counts.
  - An author's own words make an exception only when they give a real trade-off, what the choice
    gains and what it costs, or name the pull request or ticket that will finish the work. A note
    that only warns the next reader is neither.
  - An exception clears its own rule alone: go on with the others.
- **Name the cause, never a what-if:** report that something can go wrong only when all three hold.
  A query that loads a whole table is a finding; a process that might be killed midway, or a line
  that might raise, is not.
  - You can cite what triggers it, in the code, in a caller or in what a dependency documents; an
    entry point open to outsiders gets whatever they send.
  - This change brings it about, not the machine or the platform it runs on.
  - It is about this code, and would not fit any other change just as well.
- **Each on its own:** every rule met is a finding with its ID, once for each place, and each
  counts. The same facts can meet several rules; never merge them.
- **Why it matters here:** start from the rule's consequence and name what it affects in this
  repository, with its reach (function, module, shared interface, stored data) and whether others
  will copy it.
- **Where it belongs:** with several changes, such as a stack, each item goes on the change whose
  diff introduced the line; one that spans several goes on the lowest it involves.
- **The repository's own instructions win:** they can turn a rule off or change its handling by ID.
  Such an instruction does not apply to the change that adds it; name it in the result instead.
- **Missed breaks:** when the owner points one out, record the convention in the repository's notes
  in memory.

## Handling

Take the handling from the rule's own column. When it lists several, they run from the lowest
priority to the highest: take the last one whose condition holds. For a problem no rule covers, name
its consequence and do the same with this table. Clarify is yours, never a rule's.

| Handling | When |
|---|---|
| Clarify | An element depends on an intent, you looked, and neither the code, the ticket nor the description says it; ask only when the answer decides whether there is a finding, and say what it changes |
| Check | Only a fact outside the change that no public documentation gives can settle it, so its author confirms before merging; it is not a defect, so never claim that something fails |
| Raise | Leaving it has a gain as well as a cost, or another way is worth considering, such as when the nearest modules do it both ways; give both sides, and the author decides |
| Fix | Merging it causes harm you can name, is hard to undo later, or gains nothing, however small it is |

The verdict is pass when there is nothing to fix, raise or clarify and every check passed, yours and
the continuous integration results the task gives; otherwise it is changes required.
