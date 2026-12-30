---
paths:
  - "scripts/**"
  - "pyproject.toml"
  - ".github/workflows/**"
---

# Scripts

- **Entry points:** scripts/check.py and scripts/install.py, run with uv from the repository root.
- **Layers:** scripts/harness/ follows Clean Architecture's rings: entities (rules/ holds pure
  functions), use_cases, adapters, entrypoints. Imports point inward and are absolute
  (`harness.<layer>.<module>`), and every model is a strict, frozen Pydantic model.
- **Checks:** every rule a tool can decide is checked by scripts/check.py. Add one as a pure
  function in scripts/harness/entities/rules/ with a test, never as a separate script.
- **Tests:** in scripts/tests/, rules on in-memory snapshots; adapters, command lines and the
  installer on temporary folders. Every bug fix comes with a test that fails without it.
- **Style:** functions and methods never start with an underscore, a docstring is one line, and
  every function outside the tests is annotated.
- **Packages:** prefer a mainstream package to hand-written parsing; add it with `uv add`, so
  uv.lock pins it. Only adapters/ may import one, except Pydantic, which every layer's models use.
- **Before a pull request,** as CI does: `uv run pytest`, `uv run ruff check`,
  `uv run ruff format --check` and `uv run ty check`, from the repository root.
