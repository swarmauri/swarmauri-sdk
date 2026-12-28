from typing import Literal

import numpy as np
from pydantic import ConfigDict, Field
from swarmauri_core.vectors.IVector import IVector

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


from swarmauri_values.vectors.Vector import Coordinate as Coordinate
from swarmauri_values.vectors import Vector as VectorData


@ComponentBase.register_model()
class VectorBase(VectorData, ComponentBase):
    """Compatibility adapter for registered Vector components."""

    model_config = ConfigDict(validate_assignment=True)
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
