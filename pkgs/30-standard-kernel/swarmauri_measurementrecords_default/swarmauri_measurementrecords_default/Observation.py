from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.ObservationBase import ObservationBase


@ComponentBase.register_type(ObservationBase, "Observation")
class Observation(ObservationBase):
    """Default Observation implementation."""

    type: Literal["Observation"] = "Observation"
