import pytest
from swarmauri_invocationrecords_default import (
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.invocations import IInvoker
from swarmauri_permission_default import Permission
from swarmauri_intentresolver_rule import RuleIntentResolver
from swarmauri_invoker_intent import IntentInvoker


class Unexpected(IInvoker):
    async def invoke(self, request, context):
        pytest.fail("unexpected dispatch")


@pytest.mark.unit
@pytest.mark.parametrize(
    "task,operation", [("other", "read"), ("review", "write")]
)
async def test_prompt_cannot_expand_authority(task, operation):
    resolver = RuleIntentResolver(routes={"show": operation})
    invoker = IntentInvoker(
        resolver=resolver, routes={operation: Unexpected()}
    )
    request = InvocationRequest(
        "id",
        "edge",
        task,
        "read",
        Permission("read", "brief", "team"),
        {"resource": "brief", "prompt": "show"},
    )
    with pytest.raises(PermissionError):
        await invoker.invoke(request, InvocationContext("actor", "review"))
