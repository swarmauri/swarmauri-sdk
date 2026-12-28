from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import AnswerMessage as MessageData


@ComponentBase.register_type(MessageBase, "AnswerMessage")
class AnswerMessage(MessageData, MessageBase):
    """Registered adapter for the portable AnswerMessage."""
