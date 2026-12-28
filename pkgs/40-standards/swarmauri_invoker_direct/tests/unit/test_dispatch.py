"""Exercise direct dispatch through the public invocation contract."""

from dataclasses import replace

import pytest
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
    InvocationResult,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_direct import DirectInvoker

permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
@pytest.mark.parametrize(
    "change",
    [
        dict(task_id="other"),
        dict(edge_id="other"),
        dict(operation="write"),
        dict(permission=Permission("read", "brief", "other")),
        dict(arguments={"resource": "other"}),
    ],
)
async def test_binding_rejects_before_dispatch(change):
    invoker = DirectInvoker(
        edge=edge, handler=lambda **kw: pytest.fail("unexpected dispatch")
    )
    with pytest.raises(PermissionError):
        await invoker.invoke(replace(request, **change), context)


@pytest.mark.unit
async def test_sync_value_and_exceptions():
    invoker = DirectInvoker(
        edge=edge, handler=lambda resource: {"brief": 0}[resource]
    )
    assert await invoker.invoke(request, context) == InvocationResult("id", 0)
    with pytest.raises(PermissionError):
        await invoker.invoke(request, replace(context, actor="guest"))
    with pytest.raises(PermissionError):
        await DirectInvoker(
            edge=replace(edge, delegated=True), handler=str
        ).invoke(request, context)
    with pytest.raises(TypeError):
        await invoker.invoke(
            replace(
                request, arguments={"resource": "brief", "unexpected": True}
            ),
            context,
        )
