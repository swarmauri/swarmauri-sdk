from typing import NamedTuple
from urllib.parse import SplitResult, urlunsplit


class Address(NamedTuple):
    """Represent the peer address supplied in the ASGI scope."""

    host: str
    port: int


class URL(SplitResult):
    """Expose the parts and string representation of the incoming URL."""

    def __str__(self) -> str:
        return urlunsplit(self)
