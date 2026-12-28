"""Provider contract for intents."""

from abc import ABC, abstractmethod

from .IIntent import IIntent


class IIntentResolver(ABC):
    """Propose intents without executing side effects."""

    @abstractmethod
    async def resolve(self, prompt: str) -> IIntent: ...
