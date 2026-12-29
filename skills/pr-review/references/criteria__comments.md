# pr-review comments

How to label review comments, and propose tools for recurring findings. Read this before labeling
findings. The verdict the labels lead to is in references/criteria__verdict.md.

Table of contents: Levels, Recurring findings.

## Levels

| Label | When | Length |
|---|---|---|
| concern | An objective, concrete risk: in a situation you can name, something breaks and causes a harm you can name. | Two or three sentences. |
| check | A must-check finding: the change alone cannot tell, and the author has to confirm before merging. | One or two sentences: what to confirm. |
| suggestion | Nothing is seriously wrong, but a known, objectively better way exists. | One or two sentences: the alternative and its benefit. |
| question | Several approaches are valid and none is clearly better, but another seems a better fit to you. | One open question asking for the author's judgment. |
| nit | A small polish, such as a name that breaks the local pattern. | One line, marked optional. |

A must-fix finding from code-maintainer is always a concern, for the consequence its rule states,
and a must-check is always a check. Any other concern without a concrete situation and harm is a
question.

Label every other finding by its impact and reach in this repository, never by its kind: the same
kind can take any level. Self mode is the one exception: references/practice__modes.md makes a
convention break with a precedent a concern.

| Finding | concern | suggestion | nit |
|---|---|---|---|
| An extra package doing what an installed one does | The two treat the same public payload differently. | Shared code adopts it, and others will copy it. | A one-off script uses it. |
| Code outside the module that owns its concern | It creates an import cycle or inverts the layers. | The next change will look for it in the wrong place. | Only its file placement differs. |
| A missing or wrong type annotation | A wrong annotation on a public interface misleads its callers. | A new public function has none where its siblings do. | A local helper inside a test. |

A departure from the repository's settled way that others will copy is at least a suggestion,
because a pattern left in place gets copied again. Link its precedent in the comment. When the
nearest modules do it both ways, ask which to follow instead.

## Recurring findings

When code-maintainer marks a finding as recurring in this repository, a comment is the most
expensive fix: it catches the problem once, after the fact. In the field for the owner, add one line
proposing the lint rule, type or test that would catch it before review. Keep the posted comment at
its level's length, and never mention the proposal in it.
