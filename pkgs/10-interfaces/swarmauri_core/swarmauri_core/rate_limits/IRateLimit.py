from abc import ABC, abstractmethod


class IRateLimit(ABC):
    """Interface for rate limiting mechanisms."""

    @abstractmethod
    def allow(self, tokens: int = 1) -> bool:
        """
        Attempt to consume tokens and return whether the request is allowed.

        Negative counts raise ValueError. Zero succeeds without refilling
        or consuming tokens. Neither case changes the limiter's state.
        """

    @abstractmethod
    def available_tokens(self) -> int:
        """Return the number of currently available tokens."""

    @abstractmethod
    def refill(self) -> None:
        """Refill tokens based on elapsed time or other strategy."""
