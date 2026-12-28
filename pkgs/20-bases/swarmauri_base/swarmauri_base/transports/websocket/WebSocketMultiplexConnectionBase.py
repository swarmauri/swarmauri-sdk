"""Base for genuine channel-multiplexed WebSocket protocols."""

from abc import ABC

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.transports.i_websocket_multiplex import (
    IWebSocketMultiplexConnection,
)

from .WebSocketConnectionBase import WebSocketConnectionBase


@ComponentBase.register_model()
class WebSocketMultiplexConnectionBase(
    IWebSocketMultiplexConnection, WebSocketConnectionBase, ABC
):
    pass
