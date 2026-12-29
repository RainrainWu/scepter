# pr-review comments

How to label review comments, propose tools for recurring findings, and choose the suggested
verdict. Read this before labeling findings. Leaving them in a pending review and keeping each pull
request's readiness are in references/practice__pending-review.md.

Table of contents: Levels, Recurring findings, Suggested verdict.

## Levels

| Label | When | Length |
|---|---|---|
| concern | An objective, concrete risk: in a situation you can name, something breaks and causes a harm you can name. | Two or three sentences. |
| suggestion | Nothing is seriously wrong, but a known, objectively better way exists. | One or two sentences: the alternative and its benefit. |
| question | Several approaches are valid and none is clearly better, but another seems a better fit to you. | One open question asking for the author's judgment. |
| nit | A small polish, such as a comment or a name that breaks the local pattern. | One line, marked optional. |

code-maintainer's must-fix findings become concerns, its should-fix findings suggestions, or nits
when only polish is left, and its questions stay questions. Self mode has one exception, in
references/practice__modes.md. A finding others are likely to copy is never a nit. A concern without
a concrete situation and harm is a question. Link a finding's precedent in the comment.

## Recurring findings

When code-maintainer marks a finding as recurring in this repository, a comment is the most
expensive fix: it catches the problem once, after the fact. In the field for the owner, add one line
proposing the lint rule, type or test that would catch it before review. Keep the posted comment at
its level's length, and never mention the proposal in it.

## Suggested verdict

- Request changes when there is at least one concern.
- Comment when there are suggestions or questions but no concern.
- Approve when there is nothing, or only nits.
- In self mode, approve means ready to ask for reviewers.
- In dependency mode, also recommend whether to approve and merge, for the owner to decide: yes only
  when the verdict is approve and no decision needs a human call. Draft the verdict comment to
  assets/verdict-comment.schema.json; it is posted only as the body of an approval the owner said
  yes to, never by this skill. One line per item; detail stays in the draft. Never name a person,
  an internal system or a deployment target in it.
