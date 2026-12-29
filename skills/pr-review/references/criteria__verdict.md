# pr-review verdict

The one conclusion of the review, chosen per pull request in every mode. Read this after labeling
with references/criteria__comments.md, before the pending review.

Table of contents: Suggested verdict, What follows, Quality record.

## Suggested verdict

Take the first row that applies.

| Suggested verdict | When |
|---|---|
| After its base | It sits above a pull request that is sent back: its findings still count, but its verdict waits, because fixing the base will move it |
| Send back | Three or more concerns in its own diff |
| Request changes | One or two concerns |
| Comment | A question, a decision that needs a human call, or a check that has not passed: one code-maintainer ran, or continuous integration on its head |
| Approve with suggestions | Only suggestions, checks for the author or nits, with at least one suggestion or check |
| Approve | Nothing, or only nits |

Count every labeled finding, including one left out of the comments because an open thread already
raises it, its line is outside the diff, or the comment limit dropped it.

## What follows

- Send back or request changes: draft the review body: one line asking the author to address the
  concerns and request review again, then each concern in one line with its location, at most five.
  It critiques the code, never the author.
- Request changes and comment ask the owner to read the change first; the pending review waits for
  them. After its base has no suggested action until the base is fixed.
- The caller puts send back, approve with suggestions and approve to the owner as one question per
  stack: apply the suggested action (submit the pending review requesting changes with the drafted
  body, or approving), leave it pending, or neither.
- Self mode: either approval means ready to ask for reviewers.
- Dependency mode: also recommend whether to approve and merge, for the owner to decide: yes only
  when the verdict is approve. Draft the verdict comment to assets/verdict-comment.schema.json; it
  is posted only as the body of an approval the owner said yes to, never by this skill. One line per
  item; detail stays in the draft. Never name a person, an internal system or a deployment target
  in it.

## Quality record

For the caller's memory, per pull request: its author, link, date, suggested verdict, its number of
concerns and their categories, and whether its checks passed.
