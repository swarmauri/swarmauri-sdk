from dataclasses import dataclass
from .fitness import Fitness
from .candidate import Text


@dataclass(frozen=True)
class Work:
    run: str
    generation: int
    candidate: Text
    model: str
    task: str
    replicate: int
    seed: int


@dataclass(frozen=True)
class Answer:
    work: Work
    fitness: Fitness
    evidence: str = ""
    failures: tuple[str, ...] = ()
