"""Carry host-established identity and task authority."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvocationContextBase


@ComponentBase.register_type(InvocationContextBase, "InvocationContext")
class InvocationContext(InvocationContextBase):
    """Carry host-established identity and task authority."""

    type: Literal["InvocationContext"] = "InvocationContext"
