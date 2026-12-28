"""Return a bounded page of output and its continuation cursor."""

from typing import Literal
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import ProcessOutputBase
from .ProcessEvent import ProcessEvent


@ComponentBase.register_type(ProcessOutputBase, "ProcessOutput")
class ProcessOutput(ProcessOutputBase):
    """Return a bounded page of output and its continuation cursor."""

    type: Literal["ProcessOutput"] = "ProcessOutput"
    events: tuple[ProcessEvent, ...] = Field(default_factory=tuple)
