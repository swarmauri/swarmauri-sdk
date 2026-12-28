"""Structural contracts for transports values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IProtocolValue: TypeAlias = IEnumValue[
    Literal[
        "TCP",
        "UDP",
        "UDS",
        "TLS",
        "QUIC",
        "HTTP1",
        "H2",
        "WS",
        "MTLS",
        "STDIO",
    ],
    int,
]
IIOModelValue: TypeAlias = IEnumValue[Literal["STREAM", "DATAGRAM"], int]
ICastValue: TypeAlias = IEnumValue[
    Literal["UNICAST", "MULTICAST", "BROADCAST", "ANYCAST"], int
]
IFeatureValue: TypeAlias = IEnumValue[
    Literal[
        "RELIABLE",
        "ORDERED",
        "ENCRYPTED",
        "AUTHENTICATED",
        "MUTUAL_AUTH",
        "LOCAL_ONLY",
        "MULTIPLEX",
        "TERMINATED_AT_SIDECAR",
    ],
    int,
]
ISecurityModeValue: TypeAlias = IEnumValue[
    Literal["NONE", "TLS", "MTLS", "SSH", "MESH_MTLS"], int
]
IAddressSchemeValue: TypeAlias = IEnumValue[
    Literal[
        "TCP",
        "UDP",
        "UDS",
        "TLS",
        "QUIC",
        "HTTP",
        "HTTPS",
        "H2C",
        "MTLS",
        "STDIO",
    ],
    int,
]
