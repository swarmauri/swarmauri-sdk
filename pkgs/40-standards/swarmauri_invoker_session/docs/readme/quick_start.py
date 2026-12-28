"""Run the session invocation example locally."""

import asyncio

from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_session import SessionInvoker


async def main():
    permission = Permission("documents:read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "read-brief",
        "editor",
        "documents",
        "read",
        (permission,),
        delegated=False,
    )
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        edge.edge_id,
        context.task_id,
        "read",
        permission,
        {"resource": "brief", "input": "summary"},
    )

    class LocalSession:
        def __init__(self):
            self.turns = 0

        async def arun(self, input_data):
            self.turns += 1
            return f"{self.turns} {input_data}"

        async def aclose(self):
            self.turns = 0

    invoker = SessionInvoker(
        edge=edge, session=LocalSession(), task_id=context.task_id
    )
    try:
        result = await invoker.invoke(request, context)
        print(result.value)
    finally:
        await invoker.aclose()


if __name__ == "__main__":
    asyncio.run(main())
