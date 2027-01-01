# pr-review trust levels

How far the owner's trust in an author, and the author's earlier reviews, change a peer review. Read
this in peer mode, before collecting a pull request. Self and dependency mode have no levels.

Table of contents: Levels, Entry check, Earlier reviews.

## Levels

The caller names each author's level; one it does not name is standard. In a stack, each pull
request takes its own author's.

| Level | For | What changes |
|---|---|---|
| trusted | An author whose judgment the owner relies on | A raise item is a question at most, since the choice is theirs, but counts as a suggestion for the verdict. No nit is posted. The verdict is never send back. |
| standard | Everyone else | Nothing |
| gated | An author whose pull requests cost the owner time before they are ready | The entry check comes first. Once it passes, nothing else changes. |

- No level changes what is looked for or how a fix item is handled, security included: the draft
  lists every finding for the owner, one left out of the comments under "Not placed inline".

## Entry check

For a gated author, on every review request, from the start each time. Check only these, from the
pull request, its checks and a search of the repository:

| Item | Fails when |
|---|---|
| checks | A continuous integration check failed on its head and does not fail on its base |
| description | It does not say what changes and why, or it says something the diff contradicts |
| nonexistent names | The diff uses a function, setting or package that exists neither in the repository nor in the version it depends on |
| earlier problems | A problem from an earlier review has neither a fix in the code nor a reply |

- When any item fails, leave this pull request out of the review task and write no comments or
  pending review for it: its verdict is send back, and the drafted body lists what to do before
  asking again, one line per failed item with its location. The caller submits that body alone on
  the owner's yes. Start no review task when no pull request is left.
- A secret in the diff stops the run first, whatever the entry check finds.
- A pending check, or an item you cannot decide from these sources, does not fail; say so in the
  draft.

## Earlier reviews

When the caller passes an author's records from earlier pull requests, use only those of this
repository:
- **What recurs** goes into the review task as places to check first, naming the problem and never
  the author. It is no evidence: a finding still rests on this diff alone.
- **A comment they declined with a reason:** post one of the same kind only when that reason does
  not hold here, and say why it does not.
