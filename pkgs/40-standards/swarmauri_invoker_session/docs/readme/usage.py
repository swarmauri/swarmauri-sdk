"""Run the session invocation example locally."""

from pydantic import Field
from swarmauri_livecapabilities_default import LiveCapabilities
import asyncio

from swarmauri_agent_realtime import RealtimeAgent
from swarmauri_base.live_models.events.TextDeltaEvent import TextDeltaEvent
from swarmauri_base.live_models.events.TurnCompleteEvent import (
    TurnCompleteEvent,
)
from swarmauri_base.live_models.LiveModelBase import LiveModelBase
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_session import SessionInvoker


class LocalStream:
    """Emit two local events per turn without contacting a provider."""

    def __init__(self):
        self.turn = 0

    async def asend(self, data):
        self.turn += 1
        self.reply = f"{self.turn} {data}"

    async def astream(self):
        yield TextDeltaEvent(payload=self.reply)
        yield TurnCompleteEvent()

    async def aclose(self):
        self.turn = 0


class LocalModel(LiveModelBase):
    capabilities: LiveCapabilities = Field(default_factory=LiveCapabilities)

    async def aconnect(self, config):
        return LocalStream()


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

    agent = RealtimeAgent(live_model=LocalModel())
    invoker = SessionInvoker(edge=edge, session=agent, task_id=context.task_id)
    try:
        result = await invoker.invoke(request, context)
        print(result.value.turn.output_text)
        followup = request.revised(
            invocation_id="call-2",
            arguments={"resource": "brief", "input": "more"},
        )
        result = await invoker.invoke(followup, context)
        print(result.value.turn.output_text)
    finally:
        await invoker.aclose()


if __name__ == "__main__":
    asyncio.run(main())
