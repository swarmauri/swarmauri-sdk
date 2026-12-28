"""Vocabulary for host-admitted decisions."""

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
