from abc import ABC, abstractmethod

from swarmauri_core.tools.ITool import ITool


class IChainStep(ABC):
    """
    Represents a single step within an execution chain.
    """

    key: str
    method: ITool
    args: tuple
    kwargs: dict[str, object]

    @abstractmethod
    def get_key(self) -> str:
        pass
