from typing import Literal, Union

from pydantic import ConfigDict, Field
from swarmauri_core.conversations.IConversation import IConversation

from swarmauri_base.ComponentBase import (
    ComponentBase,
    ResourceTypes,
    SubclassUnion,
)
from swarmauri_base.messages.MessageBase import MessageBase


@ComponentBase.register_model()
class ConversationBase(IConversation, ComponentBase):
    """
    Concrete implementation of IConversation, managing conversation history and
    operations.
    """

    messages: list[SubclassUnion[MessageBase]] = Field(
        default_factory=list,
        description="Messages retained by the conversation.",
    )
    resource: ResourceTypes = Field(default=ResourceTypes.CONVERSATION)
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["ConversationBase"] = "ConversationBase"

    @property
    def history(self) -> list[SubclassUnion[MessageBase]]:
        """
        Provides read-only access to the conversation history.
        """
        return self.messages

    @property
    def _history(self) -> list[SubclassUnion[MessageBase]]:
        """Return the stored messages for legacy conversation subclasses."""
        return self.messages

    @_history.setter
    def _history(self, messages: list[SubclassUnion[MessageBase]]) -> None:
        """Replace stored messages for legacy conversation subclasses."""
        self.messages = messages

    def add_message(self, message: SubclassUnion[MessageBase]):
        self.messages.append(message)

    def remove_message(self, message: SubclassUnion[MessageBase]):
        """
        Remove a message from the history

        @param message: Message to remove from the history
        @return None
        """
        if self.messages and message in self.messages:
            self.messages.remove(message)

    def add_messages(self, messages: list[SubclassUnion[MessageBase]]) -> None:
        """Add messages in order using the conversation's single-message rules.

        Subclass validation and history limits apply to each insertion. If an
        insertion raises, earlier insertions are retained and later messages
        are not processed.

        Args:
            messages: Messages to add in their supplied order.
        """
        # A caller can pass the live history. Appending to it during
        # iteration would keep extending the batch or skip evicted items.
        if messages is self.messages:
            messages = messages.copy()
        for message in messages:
            self.add_message(message)

    def get_last(self) -> Union[SubclassUnion[MessageBase], None]:
        if self.messages:
            return self.messages[-1]
        return None

    def clear_history(self):
        self.messages.clear()
