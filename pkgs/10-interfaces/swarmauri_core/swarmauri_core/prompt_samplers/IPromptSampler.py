from abc import ABC, abstractmethod
from collections.abc import Sequence


class IPromptSampler(ABC):
    """Select prompts from stored candidates or a per-call sequence."""

    @abstractmethod
    def sample(self, prompts: Sequence[str] | None = None) -> str:
        """Return one prompt. Empty input raises ValueError."""

    @abstractmethod
    def sample_many(
        self,
        count: int,
        prompts: Sequence[str] | None = None,
        *,
        replace: bool = False,
    ) -> list[str]:
        """Select count positions, allowing reuse only when replace is true."""
