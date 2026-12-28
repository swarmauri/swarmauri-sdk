from swarmauri_base.transports.websocket.WebSocketConnectionBase import (
    WebSocketConnectionBase,
)
from .WebSocketConnection import WebSocketConnection


@WebSocketConnectionBase.register_type(
    WebSocketConnectionBase, "AsyncWebSocketConnection"
)
class AsyncWebSocketConnection(WebSocketConnection):
    """Compatibility name for connections created by ``aconnect``."""
