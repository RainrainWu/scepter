# Review practice

What to add to the review criteria in this repository. Read it with review-criteria.md, which holds
the rules, how to judge with them and how each finding is handled, before a review verdict.

- **Use your memory of the repository:** a convention it records can meet an element, and a decision
  of the owner it records can be an exception; cite the note, because its reader cannot see it.
- **Why it matters here:** start from the rule's consequence and name what it affects in this
  repository, how far it reaches and whether others will copy it. For a departure from what the
  repository already settled, cite its precedent.
- **Where it belongs:** with several changes, such as a stack, each item goes on the change whose
  diff introduced the line; one that spans several goes on the lowest it involves.
- **The repository's own instructions**, such as its CLAUDE.md files and contributing guide, are
  criteria too. Skip style that a configured linter or formatter already enforces.
- **Dismiss in the open:** return every dismissed candidate with its ground and reason, even one you
  are sure of, because the caller weighs it with what it knows and you do not.
- **Missed breaks:** when the owner points one out, record the convention in the repository's notes
  in memory.

The verdict is pass when there is nothing to fix, raise or clarify and every check passed, yours and
the continuous integration results the task gives; otherwise it is changes required.
