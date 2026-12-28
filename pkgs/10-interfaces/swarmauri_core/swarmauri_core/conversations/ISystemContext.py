from abc import ABC, abstractmethod

from swarmauri_core.messages.IMessage import IMessage


class ISystemContext(ABC):
    system_context: IMessage | None

    @abstractmethod
    def get_system_context(self) -> IMessage | None:
        pass
