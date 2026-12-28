from typing import Literal
from urllib.parse import quote
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.HttpServiceClientBase import HttpServiceClientBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ClientBase, "WebDriverClient")
class WebDriverClient(HttpServiceClientBase):
    type: Literal["WebDriverClient"] = "WebDriverClient"

    def supports(self):
        return frozenset({"sessions", "commands"})

    async def start_session(self, **capabilities):
        result = await self.request(
            "POST",
            "/session",
            json={"capabilities": {"alwaysMatch": capabilities}},
        )
        return result["value"]

    async def command(self, session, method, path="", payload=None):
        url = "/session/" + quote(session, safe="") + path
        result = await self.request(
            method,
            url,
            **({"json": payload or {}} if method == "POST" else {}),
        )
        return result["value"] if result else None

    async def end_session(self, session):
        await self.command(session, "DELETE")
