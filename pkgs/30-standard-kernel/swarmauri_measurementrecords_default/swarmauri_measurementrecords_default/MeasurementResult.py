from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementResultBase import (
    MeasurementResultBase,
)


@ComponentBase.register_type(MeasurementResultBase, "MeasurementResult")
class MeasurementResult(MeasurementResultBase):
    """Default MeasurementResult implementation."""

    type: Literal["MeasurementResult"] = "MeasurementResult"
