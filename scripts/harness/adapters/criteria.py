"""Reads the review criteria and the form of a review's findings from touchstone, at the version uv.lock pins."""

from touchstone.catalog import FINDINGS_SCHEMA, Selection, render, select

from harness.entities.installation import CriteriaSelection
from harness.entities.policy import CRITERIA_FILE, FINDINGS_FILE


class TouchstoneCriteria:
    """Implements CriteriaSource."""

    def files(self, selection: CriteriaSelection) -> dict[str, str]:
        return {
            CRITERIA_FILE: render(select(Selection(**dict(selection)))),
            FINDINGS_FILE: FINDINGS_SCHEMA.read_text(encoding="utf-8"),
        }
