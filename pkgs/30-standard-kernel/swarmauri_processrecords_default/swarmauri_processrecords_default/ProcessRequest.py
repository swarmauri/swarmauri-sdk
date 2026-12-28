"""Describe a command and its execution context."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import ProcessRequestBase


@ComponentBase.register_type(ProcessRequestBase, "ProcessRequest")
class ProcessRequest(ProcessRequestBase):
    """Describe a command and its execution context."""

    type: Literal["ProcessRequest"] = "ProcessRequest"
