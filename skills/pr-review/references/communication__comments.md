# pr-review comment writing

How to write review comments. Read this before writing them.

Table of contents: Format, Tone and limits.

## Format

Comments are scanned by people, so keep them skimmable:
- Write each to its label's shape in assets/comment.schema.json, whose rendering puts the emoji
  first, so the author can scan the review by weight. Its examples show the tone, not a script.
- Keep the lengths in references/criteria__comments.md, and one point per comment.
- One idea per part with a blank line between parts, two or more items in a list, and code, names
  and paths in backticks (a short code block for a change of a few lines).
- No greeting, sign-off or summary. Drop an optional part that has nothing in it; never leave a
  placeholder.

## Tone and limits

- Sound like a teammate in chat, not a report: plain words, short sentences, and hedged claims ("it
  looks like", "could", not "must"), because the author may know something you do not.
- Critique the code, never the author: "this function", not "you".
- Never list several examples or quote long excerpts; evidence beyond the reference links goes in
  the draft for the owner.
- Comment on the change itself. Findings about the description's wording, the rollout timing or the
  ticket's scope go in the draft for the owner, never in a comment, except a check.
- At most five comments that are neither concerns nor checks, the ones that matter most. Report how
  many minor findings were dropped, without listing them.
