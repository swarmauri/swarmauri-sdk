from typing import List, Literal, Optional

from pydantic import ConfigDict, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.conversations.ConversationBase import ConversationBase
from swarmauri_base.conversations.ConversationSystemContextMixin import (
    ConversationSystemContextMixin,
)
from swarmauri_base.conversations.ConversationMaxSizeMixin import (
    ConversationMaxSizeMixin,
)
from swarmauri_core.messages.IMessage import IMessage

from swarmauri_standard.exceptions.IndexErrorWithContext import (
    IndexErrorWithContext,
)
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.messages.FunctionMessage import FunctionMessage
from swarmauri_standard.messages.HumanMessage import HumanMessage
from swarmauri_standard.messages.SystemMessage import SystemMessage


@ComponentBase.register_type(ConversationBase, "MaxSystemContextConversation")
class MaxSystemContextConversation(
    ConversationMaxSizeMixin, ConversationSystemContextMixin, ConversationBase
):
    system_context: Optional[SystemMessage] = SystemMessage(content="")
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["MaxSystemContextConversation"] = (
        "MaxSystemContextConversation"
    )

    @field_validator("system_context", mode="before")
    def set_system_context(
        cls, value: str | SystemMessage | None
    ) -> SystemMessage | None:
        if isinstance(value, str):
            return SystemMessage(content=value)
        return value

    @property
    def history(self) -> List[IMessage]:
        """
        Get the conversation history, ensuring it starts with a 'user' message
        and alternates correctly between 'user' and 'assistant' roles.
        The maximum number of messages returned does not exceed max_size + 1.
        """
        res = []  # Start with an empty list to build the proper history

        # Attempt to find the first 'user' message in the history.
        user_start_index = -1
        for index, message in enumerate(self._history):
            if isinstance(message, HumanMessage):  # Identify user message
                user_start_index = index
                break

        # If no 'user' message is found, just return the system context.
        if user_start_index == -1:
            return [] if self.system_context is None else [self.system_context]

        # Build history from the first 'user' message ensuring alternating
        # roles.
        if self.system_context is not None:
            res.append(self.system_context)
        alternating = True
        count = 0
        for message in self._history[user_start_index:]:
            if isinstance(message, FunctionMessage):
                res.append(message)
                continue
            if count > self.max_size:  # max size
                break
            if alternating and isinstance(message, HumanMessage):
                res.append(message)
                alternating = False
                count += 1
            elif not alternating and isinstance(message, AgentMessage):
                res.append(message)
                if not message.tool_calls:
                    alternating = True
                count += 1
            elif not alternating and isinstance(message, HumanMessage):
                # If we find two 'user' messages in a row when expecting an
                # 'assistant' message, we skip this 'user' message.
                continue
            else:
                # If there is no valid alternate message to append, break the
                # loop
                break

        return res

    def add_message(self, message: IMessage):
        """
        Adds a message to the conversation history and ensures history does not
        exceed the max size.
        """
        if isinstance(message, SystemMessage):
            raise ValueError(
                f"System context cannot be set through this method on "
                f"{type(self).__name__}."
            )
        elif isinstance(message, IMessage):
            self._history.append(message)
        else:
            raise ValueError("Must use a subclass of IMessage")
        self._enforce_max_size_limit()

    def _enforce_max_size_limit(self):
        """
        Remove messages from the beginning of the conversation history if the
        limit is exceeded.
        We add one to max_size to account for the system context message
        """
        try:
            while len(self._history) > self.max_size + 1:
                self._history.pop(0)
                self._history.pop(0)
        except IndexError as e:
            raise IndexErrorWithContext(e)
