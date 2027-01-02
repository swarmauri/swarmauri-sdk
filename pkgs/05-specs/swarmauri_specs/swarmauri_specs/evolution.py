"""Transport envelope for SDK work, answer and checkpoint JSON payloads."""

from typing import Literal, TypedDict


class EvolutionEnvelope(TypedDict):
    version: Literal[1]
    kind: Literal["work", "answer", "checkpoint"]
    identity: str
    payload: str
