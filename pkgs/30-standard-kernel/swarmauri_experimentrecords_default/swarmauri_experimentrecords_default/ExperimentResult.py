from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentResultBase import (
    ExperimentResultBase,
)


@ComponentBase.register_type(ExperimentResultBase, "ExperimentResult")
class ExperimentResult(ExperimentResultBase):
    """Default ExperimentResult implementation."""

    type: Literal["ExperimentResult"] = "ExperimentResult"
