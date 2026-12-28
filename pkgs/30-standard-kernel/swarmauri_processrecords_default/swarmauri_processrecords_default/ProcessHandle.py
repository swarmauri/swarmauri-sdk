"""Identify a process owned by one backend instance."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import ProcessHandleBase


@ComponentBase.register_type(ProcessHandleBase, "ProcessHandle")
class ProcessHandle(ProcessHandleBase):
    """Identify a process owned by one backend instance."""

    type: Literal["ProcessHandle"] = "ProcessHandle"
