from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import AgentMessage as MessageData
from swarmauri_values.messages import UsageData as UsageData


@ComponentBase.register_type(MessageBase, "AgentMessage")
class AgentMessage(MessageData, MessageBase):
    """Registered adapter for the portable AgentMessage."""
