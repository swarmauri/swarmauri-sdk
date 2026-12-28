"""Describe one attempt; invocation_id is the idempotency key."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvocationRequestBase
from swarmauri_permission_default import Permission


@ComponentBase.register_type(InvocationRequestBase, "InvocationRequest")
class InvocationRequest(InvocationRequestBase):
    """Describe one attempt; invocation_id is the idempotency key."""

    type: Literal["InvocationRequest"] = "InvocationRequest"
    permission: Permission
