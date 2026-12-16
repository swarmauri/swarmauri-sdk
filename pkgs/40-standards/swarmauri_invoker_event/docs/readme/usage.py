"""Run the event invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_event import EventInvoker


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
        {"resource": "brief"},
    )
    queue = asyncio.Queue(maxsize=4)
    invoker = EventInvoker(
        edge=edge, topic="document.ready", publish=queue.put
    )
    await invoker.invoke(request, context)
    event = await queue.get()
    print(event.topic, event.request.arguments["resource"])

    await invoker.invoke(replace(request, invocation_id="call-2"), context)
    print((await queue.get()).request.invocation_id)


if __name__ == "__main__":
    asyncio.run(main())
