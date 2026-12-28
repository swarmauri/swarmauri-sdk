"""Exercise tool dispatch through the public invocation contract."""

import pytest
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_tool import ToolInvoker


class Reader(ToolBase):
    name: str = "reader"

    def __call__(self, resource):
        return resource.upper()


permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
@pytest.mark.parametrize("approved", [True, False])
async def test_tool_preserves_approval_and_call_id(approved):
    policy = ToolExecutionPolicy(
        require_approval=True, approval_callback=lambda req: approved
    )
    invoker = ToolInvoker(
        edge=edge, tool=Reader(), executor=ToolExecutorBase(policy=policy)
    )
    outcome = await invoker.invoke(request, context)
    assert outcome.invocation_id == outcome.value.call_id == "id"
    assert outcome.value.status == ("completed" if approved else "denied")
    assert outcome.value.value == ("BRIEF" if approved else None)
