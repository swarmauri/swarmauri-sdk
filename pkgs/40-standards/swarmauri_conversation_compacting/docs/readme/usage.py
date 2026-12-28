from swarmauri_conversation_compacting import CompactingConversation
from swarmauri_message_agent import AgentMessage

conversation = CompactingConversation(keep_recent_turns=1)
conversation.add_messages(
    [
        AgentMessage(role="user", content="Use Python 3.12 for this project."),
        AgentMessage(content="I'll target Python 3.12."),
        AgentMessage(
            role="user", content="What should the project metadata say?"
        ),
    ]
)

plan = conversation.plan_compaction()
if plan is not None:
    # Summarize plan.previous_summary together with plan.older_messages.
    conversation.apply_compaction(plan, "The project targets Python 3.12.")
