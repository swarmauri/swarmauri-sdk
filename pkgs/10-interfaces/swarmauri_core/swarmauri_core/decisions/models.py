"""Immutable data passed to planning providers. No live controller handles."""

from dataclasses import dataclass
from typing import Literal

Action = Literal[
    "start",
    "advance",
    "pause",
    "resume",
    "stop",
    "wait",
    "complete",
    "clarify",
    "confirm",
    "approve",
]


@dataclass(frozen=True)
class Decision:
    """Propose a task transition or a transition for one named binding."""

    action: Action
    target: str = ""
    question: str = ""
    driver: str = ""


@dataclass(frozen=True)
class Observation:
    """A point-in-time view of the actions a host is willing to consider."""

    task_id: str
    objective: str
    states: tuple[tuple[str, str], ...]
    allowed: tuple[Decision, ...]
    answers: tuple[tuple[str, str], ...] = ()
    instructions: tuple[str, ...] = ()
    results: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class PendingInteraction:
    """A single-use question associated with one execution boundary."""

    interaction_id: str
    decision: Decision
    execution_id: str | None = None
    revision: int | None = None
