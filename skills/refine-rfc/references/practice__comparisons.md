# refine-rfc comparison practice

How to frame and run a comparison of alternative tools or approaches, and give its verdict. Read
this before sending either comparison task, and again before writing the comparison, with the
aspects in references/criteria__comparisons.md.

Table of contents: Framing, Evidence, Verdict and highlights.

## Framing

- Decision: one sentence naming what is being chosen and for what.
- Candidates: those the Prompts name, plus keeping the current state as the baseline whenever one
  exists. When the Prompts name fewer than two, tech-scout shortlists at most three, marked as
  proposed. A candidate the requirements rule out stays listed with the reason, not scored.
- Criteria, set before any scoring and applied to every candidate the same way: hard requirements
  first (a candidate that fails one is disqualified and not scored further), then weighted ones,
  each high, medium or low from the requirements; a proposed weight is marked as an assumption.
- Beyond the checked aspects, always weigh migration effort, reversibility and lock-in, and
  maturity and maintenance health, under Synergy or Pros & Cons Highlights.

## Evidence

- tech-scout gathers the facts per candidate and aspect: versions, license, maintenance health,
  security advisories and breaches, documented limits, support terms and prices, each with a
  source and the date it was read. It analyzes only; it never drafts the verdict.
- architect judges fit, trade-offs and migration against the codebase and the requirements.
- Every rating rests on evidence or is marked as an assumption. Vendor material alone never settles
  a row that decides the outcome.
- Pin versions and dates; a comparison goes stale when a candidate ships a major release.

## Verdict and highlights

- Recommend one candidate, or keeping the current state, with a confidence level, the two or three
  reasons that decided it, and the trade-offs it accepts.
- Say what would change the verdict, and what stays unconfirmed.
- When the remaining uncertainty decides the outcome, recommend a time-boxed proof of concept with
  its success criteria instead of a final pick.
- Pros & Cons Highlights zoom in only on the aspects where candidates differ in a way that matters:
  the context, each candidate's pros and cons there, and the impact going forward.
- A choice that is a value trade-off, or hard to reverse, goes under "Decisions that need a human
  call" with the options, even when a verdict is given.
- Keep it reviewable in one pass: the table and the verdict carry the decision.
