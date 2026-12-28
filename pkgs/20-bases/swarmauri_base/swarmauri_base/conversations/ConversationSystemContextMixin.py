from pydantic import BaseModel, ConfigDict
from swarmauri_core.conversations.ISystemContext import ISystemContext
from swarmauri_core.messages.IMessage import IMessage


class ConversationSystemContextMixin(ISystemContext, BaseModel):
    system_context: IMessage | None
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def get_system_context(self) -> IMessage | None:
        return self.system_context
