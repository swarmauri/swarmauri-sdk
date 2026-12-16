"""An interpretation proposed by an intent resolver."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Intent:
    """A missing operation means the caller must clarify before dispatch."""

    operation: str | None
    question: str = ""

    def __post_init__(self):
        if bool(self.operation) == bool(self.question):
            raise ValueError(
                "Specify one operation or a clarification question"
            )
