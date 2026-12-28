from abc import ABC, abstractmethod

from swarmauri_core.conversations.IConversation import IConversation


class IAgentConversation(ABC):
    conversation: IConversation

    @abstractmethod
    def get_conversation(self) -> IConversation:
        pass
