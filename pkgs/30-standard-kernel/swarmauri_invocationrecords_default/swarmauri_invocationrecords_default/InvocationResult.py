"""Return a result correlated with the submitted invocation."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvocationResultBase


@ComponentBase.register_type(InvocationResultBase, "InvocationResult")
class InvocationResult(InvocationResultBase):
    """Return a result correlated with the submitted invocation."""

    type: Literal["InvocationResult"] = "InvocationResult"
