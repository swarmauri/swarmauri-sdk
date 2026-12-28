"""Report output bytes or the final process outcome."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import ProcessEventBase


@ComponentBase.register_type(ProcessEventBase, "ProcessEvent")
class ProcessEvent(ProcessEventBase):
    """Report output bytes or the final process outcome."""

    type: Literal["ProcessEvent"] = "ProcessEvent"
