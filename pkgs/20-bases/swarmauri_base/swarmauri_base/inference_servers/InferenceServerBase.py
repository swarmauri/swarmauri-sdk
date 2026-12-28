from typing import Literal, Self

from pydantic import Field
from swarmauri_core.inference_servers import IInferenceServer
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class InferenceServerBase(IInferenceServer, ComponentBase):
    """Scope a server to an asynchronous context manager."""

    resource: str = Field(
        default=ResourceTypes.INFERENCE_SERVER.value, frozen=True
    )
    type: Literal["InferenceServerBase"] = "InferenceServerBase"

    async def __aenter__(self) -> Self:
        await self.start()
        return self

    async def __aexit__(self, exc_type, exc, traceback) -> None:
        await self.stop()
