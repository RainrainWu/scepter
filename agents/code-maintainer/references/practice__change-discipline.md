# Change discipline

Read before shaping a change and before changing a dependency. First avoid every violation in
criteria__violations.md and criteria__quality.md; this file holds what the tables do not about how
to change code and its dependencies.

Table of contents: Change discipline, Dependency changes.

## Change discipline

- Minimal diffs: change only what the task needs. Small diffs are reviewed better and reverted more
  safely.
- One concern per change: keep refactors, formatting and behavior changes apart, and never mix an
  unrequested refactor into a fix. Record other findings as follow-ups.
- Match the surrounding code: add no wrapper types or keyword-only markers where it uses none.
- Shared code reaches every caller. Before changing a shared contract, schema, prompt, configuration
  or library, find its consumers and plan versions and rollout together.
- When behavior is incomplete, ship it dark behind a flag, and know exactly what the flag does and
  does not gate.
- Keep repository instructions true: when one is wrong or stale, fix it in the same change.
- Never rewrite text that people own, such as the human-written context of a pull request, because
  it is the author's record.
- Search before adding a helper, fixture or abstraction, and report the search: "searched <where>,
  none found" is valid; silence is not.
- When adding a member to an existing set, such as a queue, a variant or an index, update every
  place that lists the set's members, and report the sweep.
- Make a repository-wide rename or API migration with a tool that edits the syntax tree, never text
  search and replace, because text matches strings, comments and look-alike names. Report the tool
  and the number of sites changed, then search for leftovers.
- When a change replaces an API or a pattern, delete the old one in the same change, or record a
  follow-up naming every remaining caller. A superseded pattern left in place gets copied again.
- Delete dead code the change touches or makes dead, within the one-concern rule; list other dead
  code you find as a follow-up.
- Use the closest existing implementation of the same kind as the template for an external
  interface, after checking it in the dependency's source at the pinned version.
- Keep environments in step: before changing one environment's configuration, compare it with the
  others, and state the blast radius per environment on the next deploy.

## Dependency changes

- Justify every new dependency: what it replaces, why the standard library or an existing dependency
  is not enough, and how healthy its maintenance is.
- Pin versions the way the project does, update lock files through the dependency tooling rather
  than by hand, and confirm the resolved version actually changed.
- Check licenses, including those of new transitive dependencies.
- Move every place that pins the same version together: manifests, lock files, images and continuous
  integration configuration.
