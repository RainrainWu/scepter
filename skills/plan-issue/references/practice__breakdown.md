# plan-issue breakdown

The rules this skill adds to architect's own decomposition principles (vertical slices, no big-bang
changes, dependency order). Read this before sending the design task, and pass these rules to
architect with it.

Table of contents: Splitting, Size.

## Splitting

- Consistent sizing: split anything too large to review in one pull request.
- One repository and one pull request per ticket: split work that spans repositories into one
  ticket per repository, linked by dependencies.

## Size

Rate every ticket's size, so that the owner can weigh the draft list before it is created: small
(under a day), medium (up to a week) or large (longer). Split large tickets.
