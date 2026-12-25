"""The base of every model: immutable, never converting a value's type, never accepting an unknown field."""

from typing import TypeVar

from pydantic import BaseModel, ConfigDict

ValueT = TypeVar("ValueT", bound="Value")


class Value(BaseModel):
    model_config = ConfigDict(frozen=True, strict=True, extra="forbid")

    def replace(self: ValueT, **changes: object) -> ValueT:
        """A copy with these fields changed, validated as a new value; model_copy(update=...) would skip validation."""
        return self.model_validate({**dict(self), **changes})
