from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import QuestionMessage as MessageData


@ComponentBase.register_type(MessageBase, "QuestionMessage")
class QuestionMessage(MessageData, MessageBase):
    """Registered adapter for the portable QuestionMessage."""
