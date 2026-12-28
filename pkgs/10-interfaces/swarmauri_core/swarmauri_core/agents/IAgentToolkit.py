from abc import ABC, abstractmethod

from swarmauri_core.toolkits.IToolkit import IToolkit


class IAgentToolkit(ABC):
    toolkit: IToolkit

    @abstractmethod
    def get_toolkit(self) -> IToolkit:
        pass
