"""Shared WebSocket client configuration."""

from abc import ABC
from typing import Annotated

from pydantic import ConfigDict, Field
from swarmauri_core.transports.i_websocket_client import IWebSocketClient

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class WebSocketClientBase(IWebSocketClient, ComponentBase, ABC):
    resource: Annotated[
        str, resource_aliases(ResourceTypes.CLIENT.value, "ComponentBase")
    ] = Field(default=ResourceTypes.CLIENT.value, frozen=True)
    timeout: float = Field(default=60.0, gt=0)
    ping_interval: float = Field(default=20.0, gt=0)
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
