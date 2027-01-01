# pr-review verdict

The one conclusion of the review, chosen per pull request in every mode. Read this after labeling
with references/criteria__comments.md, before the pending review.

Table of contents: Suggested verdict, What follows, Quality record.

## Suggested verdict

Take the first row that applies.

| Suggested verdict | When | Then |
|---|---|---|
| Send back | Its author is gated and the entry check failed (references/criteria__trust.md) | Draft the review body that reference describes; ask the owner |
| After its base | It sits above a pull request that is sent back, and fixing the base will move it | Its findings count and it gets its comments, but no suggested action until the base is fixed |
| Send back | Three or more concerns in its own diff, unless its author is trusted | Draft the review body; ask the owner |
| Request changes | Any other concern | Draft the review body; the owner reads the change first |
| Comment | A question, a decision that needs a human call, or a check that has not passed: one code-maintainer ran, or continuous integration on its head | The owner reads the change first |
| Approve with suggestions | Only suggestions, checks for the author or nits, with at least one suggestion or check | Ask the owner |
| Approve | Nothing, or only nits | Ask the owner |

Count every labeled finding, including one left out of the comments because an open thread already
raises it or its line is outside the diff.

## What follows

- **Review body:** one line asking the author to address the concerns and request review again, then
  each concern in one line with its location. It critiques the code, never the author.
- **Ask the owner:** the caller asks one question per stack: apply the suggested action (submit the
  pending review requesting changes with the drafted body, or approving), leave it pending, or
  neither. When the owner reads the change first, the pending review waits for them.
- **Self mode:** either approval means ready to ask for reviewers.
- **Dependency mode:** also recommend whether to approve and merge, for the owner to decide: yes
  only when the verdict is approve.
  - Draft the verdict comment to assets/verdict-comment.schema.json, one line per item; detail stays
    in the draft. Never name a person, an internal system or a deployment target in it.
  - It is posted only as the body of an approval the owner said yes to, never by this skill.

## Quality record

For the caller's memory, per pull request: its author, link, date, suggested verdict, its number of
concerns and their categories, and whether its checks passed. In peer mode, also:
- the trust level it was reviewed at;
- its number of fix and raise findings as code-maintainer returned them, because labels depend on
  the level and would make records at different levels impossible to compare; leave both out when
  it was not reviewed;
- for a gated author, the entry check items that failed, or an empty list when it passed.

A record holds facts about the code, never a judgment about the author.
