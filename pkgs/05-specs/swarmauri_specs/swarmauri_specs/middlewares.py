from typing import TypedDict


class ASGIMessage(TypedDict, total=False):
    """A minimal representation of an ASGI message."""

    type: str
    body: bytes
    more_body: bool
    status: int
    headers: "list[tuple[bytes, bytes]]"
