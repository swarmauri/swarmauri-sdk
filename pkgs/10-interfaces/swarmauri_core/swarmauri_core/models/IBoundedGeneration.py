"""Token-level generation shared by local decoding backends."""

from abc import ABC, abstractmethod


class IBoundedGeneration(ABC):
    """Encode a byte packet and decode with an explicit output budget."""

    @abstractmethod
    def encode(self, packet: bytes) -> tuple[int, ...]:
        """Return the token IDs for a packet."""

    @abstractmethod
    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]:
        """Return generated text, input token count and output token count."""
