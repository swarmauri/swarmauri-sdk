"""Agent discovery and A2A 1.0 JSON-RPC delegation."""

from typing import Literal
from uuid import uuid4
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.HttpServiceClientBase import HttpServiceClientBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ClientBase, "A2AClient")
class A2AClient(HttpServiceClientBase):
    type: Literal["A2AClient"] = "A2AClient"
    card_path: str = "/.well-known/agent-card.json"
    rpc_path: str = "/"

    def supports(self):
        return frozenset({"agent_discovery", "delegation"})

    async def discover_agent(self):
        return await self.request("GET", self.card_path)

    async def delegate(self, text, *, context_id=None, task_id=None):
        message = {
            "role": "ROLE_USER",
            "messageId": uuid4().hex,
            "parts": [{"text": text}],
        }
        if context_id:
            message["contextId"] = context_id
        if task_id:
            message["taskId"] = task_id
        key = uuid4().hex
        response = await self.request(
            "POST",
            self.rpc_path,
            headers={"A2A-Version": "1.0"},
            json={
                "jsonrpc": "2.0",
                "id": key,
                "method": "SendMessage",
                "params": {"message": message},
            },
        )
        if response.get("id") != key or response.get("jsonrpc") != "2.0":
            raise ValueError("Unmatched JSON-RPC response")
        if "error" in response:
            raise RuntimeError(response["error"])
        return response["result"]
