# pr-review comments

How to weigh what the review returned, label it, and propose tools for recurring findings. Read this
before labeling. The verdict the labels lead to is in references/criteria__verdict.md.

Table of contents: Weighing, Levels, Recurring findings.

## Weighing

Go through every finding and every dismissed candidate first:
- **A reason that does not hold:** when the code or the pull request contradicts why a candidate was
  dismissed, continue the same code-maintainer instance once, with every such candidate and what
  contradicts it, to settle them again.
- **The owner's preferences**, when the caller gives them, come before the labels below: they can
  change a label, or keep a comment from being posted. Never pass them to code-maintainer, so that
  what it finds does not depend on them.
- **Nothing hidden from the owner:** the draft lists each dismissed candidate with its reason, and
  each finding a preference kept from being posted, naming the preference. Never post either.

## Levels

| Label | When | Length |
|---|---|---|
| concern | An objective, concrete risk: in a situation you can name, something breaks and causes a harm you can name. Or a cost in upkeep that gains nothing, however small. | Two or three sentences. |
| check | A check item: only a fact outside the change can settle it, and the author has to confirm before merging. | One or two sentences: what to confirm. |
| suggestion | Nothing is seriously wrong, but a known, objectively better way exists. | One or two sentences: the alternative and its benefit. |
| question | Several approaches are valid and none is clearly better, but another seems a better fit to you. Or a clarify item: only the author knows the intent. | One open question asking for the author's judgment or intent; for an intent, also what the answer changes. |
| nit | A small polish, such as a name that says too little. | One line, marked optional. |

A finding's `handling` from code-maintainer sets the label, and its fields fill the comment,
reworded as references/communication__comments.md says. Anchor it at `path` and `start_line`.

| Handling | Label | Comment fields |
|---|---|---|
| fix | concern | `problem` → what_breaks, `consequence` → impact, `fix` → idea |
| raise | suggestion, question or nit | suggestion: `alternative` → alternative; question: `alternative` → wondering, `problem` and `gain` → reasons; nit: `alternative` → change |
| check | check | the facts in `elements` → relies_on, `confirm` → confirm |
| clarify | question | `question` → wondering and ask, `answer_changes` → reasons |

- Label a raise item by its impact and `reach` in this repository, never by its kind. Between two
  alike in both, one whose `occurrence` is always or normal use ranks above an exceptional one.
- Two cases differ. In self mode, a convention break with a `precedent` is a concern whatever its
  impact, as for any code the owner writes, except that a split convention stays a question. For a
  trusted author, a raise item is a question at most (references/criteria__trust.md).
- A concern that can name neither the harm nor the needless cost is a question.
- A departure from the repository's settled way that others will copy is at least a suggestion,
  because a pattern left in place gets copied again (`likely_copied`). Link its precedent in the
  comment. When the nearest modules do it both ways, ask which to follow instead.

## Recurring findings

When code-maintainer marks a finding as `recurring`, add one line in the field for the owner
proposing the lint rule, type or test that would catch it before review, because a comment catches
it only once. Never mention the proposal in the posted comment.
