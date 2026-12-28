"""Reads the review criteria from the touchstone package, at the version uv.lock pins."""

from collections.abc import Sequence

from touchstone.catalog import load_bundles, render, select


class TouchstoneCriteria:
    """Implements CriteriaSource."""

    def criteria(self, names: Sequence[str]) -> str:
        return render(select(load_bundles(), names))
