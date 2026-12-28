from typing import Literal

from pydantic import ConfigDict, Field

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


from swarmauri_values.messages import Message as MessageData


@ComponentBase.register_model()
class MessageBase(MessageData, ComponentBase):
    """Compatibility adapter for registered Message components."""

    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    resource: str | None = Field(
        default=ResourceTypes.MESSAGE.value, frozen=True
    )
    type: Literal["MessageBase"] = "MessageBase"
