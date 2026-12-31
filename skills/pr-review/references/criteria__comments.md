# pr-review comments

How to label review comments, and propose tools for recurring findings. Read this before labeling
findings. The verdict the labels lead to is in references/criteria__verdict.md.

Table of contents: Levels, Recurring findings.

## Levels

| Label | When | Length |
|---|---|---|
| concern | An objective, concrete risk: in a situation you can name, something breaks and causes a harm you can name. Or a cost in upkeep that gains nothing, however small. | Two or three sentences. |
| check | A check item: only a fact outside the change can settle it, and the author has to confirm before merging. | One or two sentences: what to confirm. |
| suggestion | Nothing is seriously wrong, but a known, objectively better way exists. | One or two sentences: the alternative and its benefit. |
| question | Several approaches are valid and none is clearly better, but another seems a better fit to you. Or a clarify item: only the author knows the intent. | One open question asking for the author's judgment or intent; for an intent, also what the answer changes. |
| nit | A small polish, such as a name that breaks the local pattern. | One line, marked optional. |

- A fix item from code-maintainer is always a concern, for the consequence its rule states; a check
  item is always a check, and a clarify item always a question.
- Label a raise item a suggestion, question or nit by its impact and reach in this repository, never
  by its kind: a missing type annotation is a suggestion on a new public function whose siblings
  have one, and a nit on a local helper inside a test. Only self mode differs:
  references/practice__modes.md makes a convention break with a precedent a concern.
- A concern that can name neither the harm nor the needless cost is a question.
- A departure from the repository's settled way that others will copy is at least a suggestion,
  because a pattern left in place gets copied again. Link its precedent in the comment. When the
  nearest modules do it both ways, ask which to follow instead.

## Recurring findings

When code-maintainer marks a finding as recurring, add one line in the field for the owner proposing
the lint rule, type or test that would catch it before review, because a comment catches it only
once. Never mention the proposal in the posted comment.
