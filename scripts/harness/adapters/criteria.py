"""Reads the review criteria from the touchstone package, at the version uv.lock pins."""

from touchstone.catalog import Selection, render, select

from harness.entities.installation import CriteriaSelection


class TouchstoneCriteria:
    """Implements CriteriaSource."""

    def criteria(self, selection: CriteriaSelection) -> str:
        return render(select(Selection(**dict(selection))))
