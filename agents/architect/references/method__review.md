# Review method

How to review a design document as a set of topics, each traced to its causes. Read at the start
of a review task, and again before returning.

Table of contents: Steps, Before returning.

## Steps

1. Note the document's version (its revision or last-edited time), then read it whole, and its
   unresolved comment threads, so a point someone already raised is joined, not repeated.
2. Read what it builds on: the documents and tickets it links, the code it changes (the atlas
   first, when there is one) and the template it follows: the one the task names, else the one the
   document states or links; with neither, judge no section as missing.
3. Check every area in criteria__review.md. Each point worth discussing becomes one topic, tied to
   the passage it lives in by its section and a short quote; points on the same cause are one topic.
4. Trace each topic's causal chain backwards: from the passage to the decision that produced it,
   then to the requirement, constraint or earlier decision behind that, until a root the document
   or the system states. Give every link its evidence (file and line, document, ticket); mark a link
   you infer, because a reader will act on the chain.
5. List the considerations that decide the topic: the goals it serves, the trade-offs, the cost of
   changing it now and later, and what happens if it goes the other way.
6. Take a position: a view with its reason and the change that would resolve it. A value
   trade-off, an irreversible choice or a high-cost choice becomes an open question for the role
   that owns it, never a position you settle.
7. With the systems the task names, note where the design touches them, under the topic involved.
8. Rank each topic with criteria__review.md; keep at most 5 minor topics, and turn the rest into
   one-line smaller points.

## Before returning

- Every topic has its passage, a chain whose links carry evidence or are marked inferred, and a
  view with a change; a topic without evidence is dropped or turned into an open question.
- Points already raised in a thread are marked with that thread, not restated as new.
- Open questions name a role, never a person, and say whether they block.
- The verdict follows the worst rank, as criteria__review.md sets out.
