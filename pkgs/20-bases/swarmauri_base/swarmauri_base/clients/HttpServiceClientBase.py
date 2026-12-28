"""HTTP clients can borrow an application session or own one."""

from swarmauri_base.ComponentBase import ComponentBase
from typing import Any
from pydantic import PrivateAttr
from .ManagedClientBase import ManagedClientBase


@ComponentBase.register_model()
class HttpServiceClientBase(ManagedClientBase):
    _http: Any = PrivateAttr()
    _owns: bool = PrivateAttr(False)

    def __init__(self, *, endpoint=None, http_client=None, **settings):
        super().__init__(**settings)
        if http_client is None:
            if not endpoint:
                raise ValueError("Provide endpoint or http_client")
            import httpx

            http_client = httpx.AsyncClient(base_url=endpoint, timeout=30)
            self._owns = True
        self._http = http_client

    async def request(self, method, path, **kwargs):
        if not path.startswith("/") or path.startswith("//"):
            raise ValueError("Expected a local service path")
        response = await self._http.request(method, path, **kwargs)
        response.raise_for_status()
        return response.json() if response.content else None

    async def close(self):
        if self._owns:
            await self._http.aclose()
