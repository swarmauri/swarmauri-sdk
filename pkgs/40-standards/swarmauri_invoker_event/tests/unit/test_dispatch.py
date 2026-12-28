"""Exercise event dispatch through the public invocation contract."""

import asyncio
from dataclasses import replace

import pytest
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
    InvocationResult,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_event import EventInvoker

permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
async def test_publish_scoped_event():
    queue = asyncio.Queue()
    invoker = EventInvoker(edge=edge, topic="ready", publish=queue.put)
    result = await invoker.invoke(
        replace(request, parent_execution_id="spoof"), context
    )
    event = queue.get_nowait()
    assert result == InvocationResult("id", None)
    assert event.topic == "ready"
    assert event.request.parent_execution_id == "parent"
    assert not hasattr(event, "grant_id")


@pytest.mark.unit
async def test_publisher_failure_is_not_acknowledged():
    async def publish(event):
        raise RuntimeError("queue unavailable")

    with pytest.raises(RuntimeError, match="queue unavailable"):
        await EventInvoker(edge=edge, topic="ready", publish=publish).invoke(
            request, context
        )
