from typing import ClassVar, Union

from pydantic import BaseModel, ConfigDict, field_validator
from swarmauri_core.agents.IAgentSystemContext import IAgentSystemContext
from swarmauri_core.messages.IMessage import IMessage

from swarmauri_base.messages.MessageBase import MessageBase


class AgentSystemContextMixin(IAgentSystemContext, BaseModel):
    message_factory: ClassVar[type[MessageBase]]
    system_context: Union[IMessage, str]
    model_config = ConfigDict(arbitrary_types_allowed=True)

    @field_validator("system_context", mode="before")
    def set_system_context(cls, value: Union[str, IMessage]) -> IMessage:
        if isinstance(value, str):
            return cls.message_factory(content=value, role="system")
        return value

    def get_system_context(self) -> Union[IMessage, str]:
        return self.system_context
