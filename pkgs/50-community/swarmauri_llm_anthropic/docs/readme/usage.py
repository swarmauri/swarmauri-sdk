import os

from swarmauri_llm_anthropic import AnthropicModel
from swarmauri_conversation_default.Conversation import Conversation
from swarmauri_message_human.HumanMessage import HumanMessage
from swarmauri_message_system.SystemMessage import SystemMessage

conversation = Conversation()
conversation.add_message(
    SystemMessage(content="Answer in concise technical prose.")
)
conversation.add_message(HumanMessage(content="What is Swarmauri?"))

model = AnthropicModel(
    api_key=os.environ["ANTHROPIC_API_KEY"],
    name="claude-sonnet-4-0",
)
result = model.predict(
    conversation=conversation, max_tokens=256, temperature=0.2
)

print(result.get_last().content)
