from typing import Annotated, Literal

import numpy as np
from pydantic import BeforeValidator, ConfigDict, Field, FiniteFloat
from swarmauri_core.vectors.IVector import IVector

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


def _normalize_integer(value):
    # Pydantic can otherwise select the float branch for NumPy integers.
    return int(value) if isinstance(value, np.integer) else value


Coordinate = Annotated[int | FiniteFloat, BeforeValidator(_normalize_integer)]


@ComponentBase.register_model()
class VectorBase(IVector, ComponentBase):
    model_config = ConfigDict(validate_assignment=True)
    value: list[Coordinate]
    resource: str | None = Field(
        default=ResourceTypes.VECTOR.value, frozen=True
    )
    type: Literal["VectorBase"] = "VectorBase"

    def to_numpy(self) -> np.ndarray:
        """
        Convert to a numeric array, falling back to Python objects when
        NumPy's floating-point promotion would lose integer precision.

        Returns:
            np.ndarray: The numpy array representation of the vector.
        """
        array = np.array(self.value)
        if array.dtype.kind == "f" and any(
            isinstance(x, int) and x != float(x) for x in self.value
        ):
            return np.array(self.value, dtype=object)
        return array

    @property
    def shape(self):
        return self.to_numpy().shape

    def dot(self, other: IVector) -> float:
        """
        Computes the dot product with another vector.

        Args:
            other (IVector): The other vector to compute the dot product with.

        Returns:
            float: The result of the dot product.
        """
        left, right = self.to_numpy(), other.to_numpy()
        if left.dtype.kind in "iu" and right.dtype.kind in "iu":
            # Accumulate with Python integers to avoid fixed-width overflow.
            left, right = left.astype(object), right.astype(object)
        return float(np.dot(left, right))

    def __len__(self) -> int:
        return len(self.value)
