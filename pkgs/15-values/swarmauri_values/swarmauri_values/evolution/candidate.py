"""Value records for reproducible variation. No inference or selection."""

from dataclasses import dataclass
from hashlib import sha256
import json
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Candidate(Generic[T]):
    id: str
    program: T
    parents: tuple[str, ...] = ()
    operator: str = "seed"
    seed: int = 0
    generation: int = 0
    edit: str = ""

    def __post_init__(self):
        if (
            not self.id
            or self.generation < 0
            or self.id in self.parents
            or not isinstance(self.parents, tuple)
        ):
            raise ValueError("Invalid ancestry")


@dataclass(frozen=True)
class Population(Generic[T]):
    members: tuple[Candidate[T], ...]

    def __post_init__(self):
        if (
            not isinstance(self.members, tuple)
            or not self.members
            or len({c.id for c in self.members}) != len(self.members)
        ):
            raise ValueError("Expected distinct members")


Text = Candidate[tuple[str, ...]]


@dataclass(frozen=True)
class Edit:
    parent: Text
    text: str = ""
    index: int = 0
    seed: int = 0
    other: Text | None = None

    def child(self, lines: tuple[str, ...], name: str) -> Text:
        parents = (
            (self.parent,) if self.other is None else (self.parent, self.other)
        )
        if (
            not isinstance(lines, tuple)
            or not lines
            or any(not v.strip() for v in lines)
        ):
            raise ValueError("Empty instruction")
        ids = tuple(p.id for p in parents)
        key = json.dumps([ids, name, self.seed, self.index, self.text, lines])
        return Candidate(
            sha256(key.encode()).hexdigest(),
            lines,
            ids,
            name,
            self.seed,
            max(p.generation for p in parents) + 1,
            self.text,
        )
