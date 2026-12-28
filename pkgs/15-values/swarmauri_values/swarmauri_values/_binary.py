"""Lossless JSON representation for artifact and evidence bytes."""

from base64 import b64decode, b64encode
from typing import Annotated

from pydantic import BeforeValidator, PlainSerializer


def _decode(value: object) -> object:
    if isinstance(value, dict) and set(value) == {"base64"}:
        encoded = value["base64"]
        if not isinstance(encoded, str):
            raise ValueError("Expected a base64 string")
        return b64decode(encoded, validate=True)
    return value


def _encode(value: bytes) -> dict[str, str]:
    return {"base64": b64encode(value).decode("ascii")}


BinaryPayload = Annotated[
    bytes,
    BeforeValidator(_decode),
    PlainSerializer(_encode, when_used="json"),
]
