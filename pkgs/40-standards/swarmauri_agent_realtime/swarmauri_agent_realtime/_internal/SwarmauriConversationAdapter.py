from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_base.conversations.ConversationBase import ConversationBase

from .RealtimeTurn import RealtimeTurn


class SwarmauriConversationAdapter:
    def append_turn(
        self,
        conversation: ConversationBase | None,
        turn: RealtimeTurn,
    ) -> None:
        if conversation is None:
            return
        content = turn.output_text or turn.output_transcript
        if content:
            conversation.add_message(
                AgentMessage(content=content, role="assistant")
            )
