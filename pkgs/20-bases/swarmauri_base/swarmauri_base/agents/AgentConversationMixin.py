from pydantic import BaseModel, ConfigDict
from swarmauri_core.agents.IAgentConversation import IAgentConversation

from swarmauri_base.ComponentBase import SubclassUnion
from swarmauri_base.conversations.ConversationBase import ConversationBase


class AgentConversationMixin(IAgentConversation, BaseModel):
    conversation: SubclassUnion[ConversationBase]
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)

    def get_conversation(self) -> SubclassUnion[ConversationBase]:
        return self.conversation
