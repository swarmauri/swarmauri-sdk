"""Versioned transport independent of scheduler and local model runtime."""

from hashlib import sha256
from typing import Literal
from pydantic import TypeAdapter
from swarmauri_values.evolution import EvolutionEnvelope
from swarmauri_values.evolution.work import Work, Answer
from .session import State

_codecs = {
    Work: TypeAdapter(Work),
    Answer: TypeAdapter(Answer),
    State: TypeAdapter(State),
}
_types = {"work": Work, "answer": Answer, "checkpoint": State}


def pack(item: Work | Answer | State) -> EvolutionEnvelope:
    kind: Literal["work", "answer", "checkpoint"] = (
        "work"
        if isinstance(item, Work)
        else "answer"
        if isinstance(item, Answer)
        else "checkpoint"
    )
    payload = _codecs[type(item)].dump_json(item)
    return EvolutionEnvelope(
        version=1,
        kind=kind,
        identity=sha256(kind.encode() + payload).hexdigest(),
        payload=payload.decode(),
    )


def unpack(envelope: EvolutionEnvelope) -> Work | Answer | State:
    if (
        type(envelope.get("version")) is not int
        or envelope["version"] != 1
        or envelope.get("kind") not in _types
    ):
        raise ValueError("Unsupported evolution envelope")
    item = _codecs[_types[envelope["kind"]]].validate_json(
        envelope["payload"], strict=True
    )
    if pack(item) != envelope:
        raise ValueError("Inconsistent evolution payload")
    return item
