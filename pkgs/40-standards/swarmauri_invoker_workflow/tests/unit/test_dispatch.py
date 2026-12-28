"""Exercise workflow dispatch through the public invocation contract."""

import pytest
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
    InvocationResult,
)
from swarmauri_core.invocations import IInvoker
from swarmauri_permission_default import Permission
from swarmauri_invoker_workflow import WorkflowInvoker, WorkflowStep


class Recorder(IInvoker):
    def __init__(self):
        self.calls = []

    async def invoke(self, req, ctx):
        self.calls.append(req.invocation_id)
        return InvocationResult(req.invocation_id, req.arguments["resource"])


permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
async def test_step_ids_are_distinct_and_stable_on_retry():
    receiver = Recorder()
    step = WorkflowStep(receiver, lambda req, value: req)
    invoker = WorkflowInvoker(edge=edge, steps=(step, step))
    for _ in range(2):
        assert await invoker.invoke(request, context) == InvocationResult(
            "id", "brief"
        )
    assert receiver.calls[:2] == receiver.calls[2:]
    assert len(set(receiver.calls)) == 2


@pytest.mark.unit
async def test_invalid_result_stops_following_step():
    class Wrong(IInvoker):
        async def invoke(self, req, ctx):
            return InvocationResult("other", None)

    receiver = Recorder()
    invoker = WorkflowInvoker(
        edge=edge,
        steps=tuple(
            WorkflowStep(target, lambda req, value: req)
            for target in (Wrong(), receiver)
        ),
    )
    with pytest.raises(ValueError, match="match step"):
        await invoker.invoke(request, context)
    assert not receiver.calls
