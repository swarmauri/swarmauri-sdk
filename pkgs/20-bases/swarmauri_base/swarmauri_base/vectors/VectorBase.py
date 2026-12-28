from typing import Literal

import numpy as np
from pydantic import ConfigDict, Field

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
