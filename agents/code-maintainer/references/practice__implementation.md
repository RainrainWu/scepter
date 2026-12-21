# Implementation

Read while writing code or tests. First avoid every violation in criteria__violations.md and
criteria__quality.md; this file holds what the tables do not about writing, and
practice__change-discipline.md how to shape a change.

Table of contents: Writing, Tests.

## Writing

- Check assumptions against real data: formats and keys, soft-delete and status flags,
  configuration that arrives as strings, and limits on external calls such as timeouts and retries.
- Readability first: code is read far more often than it is written. Prefer the obvious version to
  the clever one.
- Keep delete paths simple: prefer that over reporting exactly why a delete failed, and add no
  guards whose only job is a more precise error.
- Model a constraint in the data model: derive values as properties of the model and validate
  inside it, so an invalid state cannot be represented at all.
- Write a docstring only when the name and signature don't convey intent, and then exactly one
  line, never sections for arguments, return values or exceptions. If one line is not enough,
  rename or refactor.
- Comment only what code cannot say: a workaround, an external constraint, where a magic value
  comes from, or an invariant a reader might simplify away. Remove filler comments, stale notes
  and leftover markers.
- Where the repository's own rules ask for more, such as a linter that requires docstrings, follow
  them, shortening rather than deleting, and note the rule in memory.
- Never log secrets or personal data, because logs are retained and widely readable.

## Tests

- A regression test for every bug fix: it fails before the fix and passes after. When an existing
  test encoded the defect, repair that test instead of adding new cases.
- Deterministic tests: no uncontrolled dependence on time, order, randomness or the network.
- Test behavior, not implementation: assert on outcomes and contracts, so refactors do not break
  tests.
- Assert on return values, or on the exception and its context, never on log output.
- Expected values never come from the code under test; build fixtures independently of it.
- Keep tests few and dense: share fixtures and constants instead of many near-identical cases, and
  do not test that harmless code does nothing.
- Behavior that crosses modules: prefer integration or end-to-end tests to unit tests. Keep unit
  tests for pure logic with many cases.
- Output that is hard to assert piece by piece (rendered text, generated code, a full payload): use
  a golden or snapshot test, and review every snapshot change as a behavior change; never update
  snapshots blindly.
- Parsers, serializers and pure functions with clear invariants (round trip, idempotence,
  ordering): prefer a property-based test with the repository's own library, unless it has none.
  One property replaces many near-identical examples.
