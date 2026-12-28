from abc import ABC, abstractmethod

from swarmauri_core.messages.IMessage import IMessage


class IAgentSystemContext(ABC):
    system_context: IMessage | str

    @abstractmethod
    def get_system_context(self) -> IMessage | str:
        pass
