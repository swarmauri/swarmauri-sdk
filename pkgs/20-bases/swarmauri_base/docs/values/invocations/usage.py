from swarmauri_base.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
    InvocationResult,
)
from swarmauri_base.permissions import Permission

item = InvocationContext("alice", "task")

permission = Permission("read", "doc:1", "tenant")
edge = EdgeAuthorizationBinding(
    "edge", item.actor, "docs", "read", (permission,)
)
request = InvocationRequest(
    "call", edge.edge_id, item.task_id, edge.operation, permission
)
assert request.to_payload()["permission"] == {
    "action": "read",
    "resource": "doc:1",
    "tenant": "tenant",
}
result = InvocationResult(request.invocation_id, "text")
assert result.to_payload() == {"invocation_id": "call", "value": "text"}
