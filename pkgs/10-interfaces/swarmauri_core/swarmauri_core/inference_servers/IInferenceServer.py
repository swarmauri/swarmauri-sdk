from abc import ABC, abstractmethod


class IInferenceServer(ABC):
    """Own a model-serving process through its readiness and shutdown."""

    @property
    @abstractmethod
    def endpoint(self) -> str:
        pass

    @abstractmethod
    async def start(self) -> None:
        """Return when the configured model can serve requests."""
        pass

    @abstractmethod
    async def stop(self) -> None:
        """Release the owned process, including after partial startup."""
        pass
