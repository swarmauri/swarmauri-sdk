"""Exercise session dispatch through the public invocation contract."""

import asyncio
from dataclasses import replace

import pytest
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_session import SessionInvoker


class Session:
    def __init__(self):
        self.history = []

    async def arun(self, input_data):
        self.history.append(input_data)
        await asyncio.sleep(0)
        self.history.append("done")
        return input_data

    async def aclose(self):
        self.history.append("closed")


permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
async def test_turns_are_serial_and_close_is_idempotent():
    session = Session()
    invoker = SessionInvoker(edge=edge, session=session, task_id="task")
    turns = [
        replace(
            request,
            invocation_id=v,
            arguments={"resource": "brief", "input": v},
        )
        for v in ("a", "b")
    ]
    results = await asyncio.gather(
        *(invoker.invoke(turn, context) for turn in turns)
    )
    assert [r.value for r in results] == ["a", "b"]
    await invoker.aclose()
    await invoker.aclose()
    assert session.history == ["a", "done", "b", "done", "closed"]
    with pytest.raises(RuntimeError, match="closed"):
        await invoker.invoke(turns[0], context)


@pytest.mark.unit
async def test_different_task_cannot_reuse_session():
    invoker = SessionInvoker(edge=edge, session=Session(), task_id="different")
    with pytest.raises(PermissionError):
        await invoker.invoke(request, context)
