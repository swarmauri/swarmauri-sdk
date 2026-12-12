import pytest
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_base.conversations.ConversationBase import ConversationBase

from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.conversations.MaxSizeConversation import (
    MaxSizeConversation,
)
from swarmauri_standard.conversations.MaxSystemContextConversation import (
    MaxSystemContextConversation,
)
from swarmauri_standard.conversations.SessionCacheConversation import (
    SessionCacheConversation,
)
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.messages.HumanMessage import HumanMessage


@pytest.mark.unit
def test_ubc_resource():
    conversation = MaxSizeConversation()
    assert conversation.resource == ResourceTypes.CONVERSATION


@pytest.mark.unit
def test_ubc_type():
    conversation = MaxSizeConversation()
    assert conversation.type == "MaxSizeConversation"


@pytest.mark.unit
def test_serialization():
    conversation = MaxSizeConversation()
    assert (
        conversation.id
        == conversation.model_validate_json(conversation.model_dump_json()).id
    )


@pytest.mark.unit
def test_conversation_max_size():
    conv = MaxSizeConversation(max_size=4)

    # Add messages and check that history doesn't exceed max_size
    conv.add_message(HumanMessage(content="human1"))
    conv.add_message(AgentMessage(content="agent1"))
    conv.add_message(HumanMessage(content="human2"))
    conv.add_message(AgentMessage(content="agent2"))
    conv.add_message(HumanMessage(content="human3"))
    conv.add_message(AgentMessage(content="agent3"))

    assert len(conv.history) == 4
    assert conv.history[0].content == "human2"
    assert conv.history[1].content == "agent2"
    assert conv.history[2].content == "human3"
    assert conv.history[3].content == "agent3"


@pytest.mark.unit
def test_add_message_removes_oldest():
    conv = MaxSizeConversation(max_size=2)

    # Add initial messages
    conv.add_message(HumanMessage(content="human1"))
    conv.add_message(AgentMessage(content="agent1"))

    assert len(conv.history) == 2
    assert conv.history[0].content == "human1"
    assert conv.history[1].content == "agent1"

    # Adding new pair of messages should remove the oldest
    conv.add_message(HumanMessage(content="human2"))
    conv.add_message(AgentMessage(content="agent2"))

    assert len(conv.history) == 2
    assert conv.history[0].content == "human2"
    assert conv.history[1].content == "agent2"


@pytest.mark.unit
def test_history_limit_respected():
    conv = MaxSizeConversation(max_size=3)

    # Adding 5 messages, expecting only the last 3 to be in history
    conv.add_message(HumanMessage(content="human1"))
    conv.add_message(AgentMessage(content="agent1"))
    conv.add_message(HumanMessage(content="human2"))
    conv.add_message(AgentMessage(content="agent2"))
    conv.add_message(HumanMessage(content="human3"))

    assert len(conv.history) == 3
    assert conv.history[0].content == "human2"
    assert conv.history[1].content == "agent2"
    assert conv.history[2].content == "human3"

    # Add another message and ensure history updates correctly
    conv.add_message(AgentMessage(content="agent3"))

    assert len(conv.history) == 2
    assert conv.history[0].content == "human3"
    assert conv.history[1].content == "agent3"


@pytest.mark.unit
def test_enforce_max_size_limit():
    conv = MaxSizeConversation(max_size=4)

    # Adding messages until the limit is reached
    conv.add_message(HumanMessage(content="human1"))
    conv.add_message(AgentMessage(content="agent1"))
    conv.add_message(HumanMessage(content="human2"))
    conv.add_message(AgentMessage(content="agent2"))
    conv.add_message(HumanMessage(content="human3"))
    conv.add_message(AgentMessage(content="agent3"))

    # Ensure only the last 4 messages are kept in history
    assert len(conv.history) == 4
    assert conv.history[0].content == "human2"
    assert conv.history[1].content == "agent2"
    assert conv.history[2].content == "human3"
    assert conv.history[3].content == "agent3"


def test_add_messages():
    conv = MaxSizeConversation(max_size=4)

    # Add multiple messages at once
    messages = [
        HumanMessage(content="human1"),
        AgentMessage(content="agent1"),
        HumanMessage(content="human2"),
        AgentMessage(content="agent2"),
    ]
    conv.add_messages(messages)

    assert len(conv.history) == 4
    assert conv.history[0].content == "human1"
    assert conv.history[1].content == "agent1"
    assert conv.history[2].content == "human2"
    assert conv.history[3].content == "agent2"


@pytest.mark.unit
@pytest.mark.parametrize(
    ("conversation_class", "expected"),
    [
        (MaxSizeConversation, ["human2", "agent2"]),
        (Conversation, ["human1", "agent1", "human2", "agent2"]),
    ],
)
def test_batch_insertion_matches_sequential_history(
    conversation_class: type[ConversationBase], expected: list[str]
) -> None:
    batch = conversation_class()
    sequential = conversation_class()
    messages = [
        HumanMessage(content="human1"),
        AgentMessage(content="agent1"),
        HumanMessage(content="human2"),
        AgentMessage(content="agent2"),
    ]

    batch.add_messages(messages)
    for message in messages:
        sequential.add_message(message)

    assert [message.content for message in batch.history] == expected
    assert batch.history == sequential.history


@pytest.mark.unit
def test_batch_insertion_preserves_messages_before_validation_error() -> None:
    batch = SessionCacheConversation(max_size=10)
    sequential = SessionCacheConversation(max_size=10)
    messages = [
        HumanMessage(content="human1"),
        AgentMessage(content="agent1"),
        HumanMessage(content="human2"),
        HumanMessage(content="invalid"),
        AgentMessage(content="not reached"),
    ]

    with pytest.raises(
        ValueError, match="Cannot have two repeating HumanMessages"
    ):
        batch.add_messages(messages)
    with pytest.raises(
        ValueError, match="Cannot have two repeating HumanMessages"
    ):
        for message in messages:
            sequential.add_message(message)

    assert batch.history == messages[:3]
    assert batch.history == sequential.history
    assert batch.get_last() == messages[2]


@pytest.mark.unit
@pytest.mark.parametrize(
    "conversation_class",
    [Conversation, MaxSizeConversation, SessionCacheConversation],
)
def test_empty_batch_preserves_history(
    conversation_class: type[ConversationBase],
) -> None:
    conversation = conversation_class()
    message = HumanMessage(content="existing")
    conversation.add_message(message)

    conversation.add_messages([])

    assert conversation.history == [message]


@pytest.mark.unit
@pytest.mark.parametrize(
    "factory",
    [
        lambda: MaxSizeConversation(max_size=4),
        lambda: MaxSystemContextConversation(
            max_size=4, system_context="rules"
        ),
        lambda: MaxSystemContextConversation(max_size=4, system_context=None),
    ],
    ids=["bounded", "with-context", "without-context"],
)
def test_batch_respects_existing_history_and_custom_limit(factory) -> None:
    batch = factory()
    sequential = batch.model_copy(deep=True)
    existing = [HumanMessage(content="old"), AgentMessage(content="reply")]
    for message in existing:
        batch.add_message(message)
        sequential.add_message(message)
    incoming = [
        HumanMessage(content="one"),
        AgentMessage(content="first"),
        HumanMessage(content="two"),
        AgentMessage(content="second"),
    ]
    batch.add_messages(incoming)
    for message in incoming:
        sequential.add_message(message)

    assert batch.messages == incoming
    assert batch.history == sequential.history


@pytest.mark.unit
def test_batch_from_live_history_processes_only_original_messages(monkeypatch):
    conversation = Conversation()
    original = [HumanMessage(content="q"), AgentMessage(content="a")]
    conversation.add_messages(original)
    insert = Conversation.add_message

    def bounded_insert(self, message):
        # Fail promptly if iteration reaches an appended item.
        assert len(self.messages) < 2 * len(original)
        insert(self, message)

    monkeypatch.setattr(Conversation, "add_message", bounded_insert)
    conversation.add_messages(conversation.history)
    assert conversation.history == original * 2
