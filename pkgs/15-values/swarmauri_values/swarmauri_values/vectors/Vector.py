from typing import Annotated, Literal

from numbers import Integral
from pydantic import BeforeValidator, ConfigDict, Field, FiniteFloat
from swarmauri_core.vectors.IVector import IVector

from pydantic import BaseModel
from uuid import uuid4


def _normalize_integer(value):
    # Pydantic can otherwise select the float branch for NumPy integers.
    return (
        int(value)
        if isinstance(value, Integral) and not isinstance(value, bool)
        else value
    )


Coordinate = Annotated[int | FiniteFloat, BeforeValidator(_normalize_integer)]


class Vector(IVector, BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    model_config = ConfigDict(validate_assignment=True)
    value: list[Coordinate]
    type: Literal["Vector"] = "Vector"

    @property
    def shape(self):
        return (len(self.value),)

    def dot(self, other: "Vector") -> float:
        """Multiply coordinates without fixed-width integer overflow."""
        return float(
            sum(a * b for a, b in zip(self.value, other.value, strict=True))
        )

    def __len__(self) -> int:
        return len(self.value)
