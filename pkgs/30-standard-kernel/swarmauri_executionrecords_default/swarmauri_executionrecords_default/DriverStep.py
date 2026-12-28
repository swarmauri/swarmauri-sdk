"""Return the next durable scheduling boundary."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions import DriverStepBase


@ComponentBase.register_type(DriverStepBase, "DriverStep")
class DriverStep(DriverStepBase):
    """Return the next durable scheduling boundary."""

    type: Literal["DriverStep"] = "DriverStep"
