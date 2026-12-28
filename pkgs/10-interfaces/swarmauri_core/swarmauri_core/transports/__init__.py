"""Transport interfaces and shared exports for Swarmauri core."""

from .capabilities import ITransportCapabilities
from .i_anycast import IAnycastTransport
from .i_appserver import HttpApp, IAppServer
from .i_bidirectional_stream import (
    IBidirectionalStreamClient,
    IBidirectionalStreamConnection,
)
from .i_broadcast import IBroadcastTransport
from .i_http_client import IHttpClient
from .i_http_retry_policy import IHttpRetryPolicy
from .i_http_response import IHttpResponse
from .i_http_stream_response import (
    IAsyncHttpStreamResponse,
    IHttpStreamResponse,
)
from .i_multicast import IMulticastTransport
from .i_managed_http_client import IManagedHttpClient
from .i_multiplex import ChannelHandle, IMultiplexTransport
from .i_peer import IPeerTransport
from .i_runnable import Handler, IRunnable, Role
from .i_unicast import IUnicastTransport
from .i_websocket_client import IWebSocketClient
from .i_websocket_connection import IWebSocketConnection, WebSocketMessage
from .i_websocket_multiplex import IWebSocketMultiplexConnection
from .ITransport import ITransport

__all__ = [
    "ChannelHandle",
    "Handler",
    "HttpApp",
    "IAnycastTransport",
    "IAppServer",
    "IAsyncHttpStreamResponse",
    "IBidirectionalStreamClient",
    "IBidirectionalStreamConnection",
    "IBroadcastTransport",
    "IHttpClient",
    "IHttpRetryPolicy",
    "IHttpResponse",
    "IHttpStreamResponse",
    "IManagedHttpClient",
    "IMulticastTransport",
    "IMultiplexTransport",
    "IPeerTransport",
    "IRunnable",
    "ITransport",
    "IUnicastTransport",
    "IWebSocketClient",
    "IWebSocketConnection",
    "IWebSocketMultiplexConnection",
    "Role",
    "ITransportCapabilities",
    "WebSocketMessage",
]
