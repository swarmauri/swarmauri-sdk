import pytest
from swarmauri_base.ComponentBase import ResourceTypes

from swarmauri_standard.conversations.MaxSystemContextConversation import (
    MaxSystemContextConversation,
)
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.messages.FunctionMessage import FunctionMessage
from swarmauri_standard.messages.HumanMessage import HumanMessage
from swarmauri_standard.messages.SystemMessage import SystemMessage


@pytest.mark.unit
def test_ubc_resource():
    conversation = MaxSystemContextConversation()
    assert conversation.resource == ResourceTypes.CONVERSATION


@pytest.mark.unit
def test_ubc_type():
    conversation = MaxSystemContextConversation()
    assert conversation.type == "MaxSystemContextConversation"


@pytest.mark.unit
def test_serialization():
    conversation = MaxSystemContextConversation()
    assert (
        conversation.id
        == conversation.model_validate_json(conversation.model_dump_json()).id
    )


@pytest.mark.unit
def test_enforce_max_size_limit():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="systest"), max_size=2
    )
    conversation.add_message(HumanMessage(content="human1"))
    conversation.add_message(AgentMessage(content="agent1"))
    conversation.add_message(HumanMessage(content="human2"))
    conversation.add_message(AgentMessage(content="agent2"))
    conversation.add_message(HumanMessage(content="human3"))

    assert len(conversation.history) == 4
    assert conversation.history[0].content == "systest"
    assert conversation.history[1].content == "human2"
    assert conversation.history[2].content == "agent2"


@pytest.mark.unit
def test_invalid_message_type():
    conversation = MaxSystemContextConversation(system_context="systest")

    with pytest.raises(ValueError) as excinfo:
        conversation.add_message("invalid message type")
    assert "Must use a subclass of IMessage" in str(excinfo.value)


@pytest.mark.unit
def test_add_system_message_raises_value_error():
    conversation = MaxSystemContextConversation()

    with pytest.raises(
        ValueError,
        match="System context cannot be set through this method on "
        "MaxSystemContextConversation.",
    ):
        conversation.add_message(SystemMessage(content="systest"))


@pytest.mark.unit
def test_consecutive_user_messages():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    conversation.add_message(HumanMessage(content="human1"))
    conversation.add_message(AgentMessage(content="agent1"))
    conversation.add_message(HumanMessage(content="human2"))
    conversation.add_message(HumanMessage(content="human3"))

    assert len(conversation.history) == 4
    assert conversation.history[0].content == "systest"
    assert conversation.history[1].content == "human1"
    assert conversation.history[2].content == "agent1"
    assert conversation.history[3].content == "human2"


@pytest.mark.unit
def test_system_context_override():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="initial context"), max_size=3
    )
    conversation.system_context = SystemMessage(content="new context")

    assert conversation.system_context.content == "new context"
    assert conversation.history[0].content == "new context"


@pytest.mark.unit
def test_add_messages():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    messages = [
        HumanMessage(content="human1"),
        AgentMessage(content="agent1"),
        HumanMessage(content="human2"),
        AgentMessage(content="agent2"),
    ]
    conversation.add_messages(messages)

    assert len(conversation.history) == 5
    assert conversation.history[0].content == "systest"
    assert conversation.history[1].content == "human1"
    assert conversation.history[2].content == "agent1"
    assert conversation.history[3].content == "human2"
    assert conversation.history[4].content == "agent2"


@pytest.mark.unit
def test_history_includes_function_messages():
    conversation = MaxSystemContextConversation(max_size=4)
    function_message = FunctionMessage(
        name="calculator", content="3", tool_call_id="call-1"
    )
    conversation.add_messages(
        [
            HumanMessage(content="Add one and two"),
            AgentMessage(
                content=None,
                tool_calls=[
                    {"id": "call-1", "function": {"name": "calculator"}}
                ],
            ),
            function_message,
            AgentMessage(content="The answer is three"),
        ]
    )

    assert function_message in conversation.history
    assert conversation.history[-1].content == "The answer is three"


@pytest.mark.unit
def test_history_empty_without_system_context():
    conversation = MaxSystemContextConversation(system_context=None)

    assert conversation.history == []


@pytest.mark.unit
def test_history_populated_without_system_context():
    conversation = MaxSystemContextConversation(system_context=None)
    conversation.add_message(HumanMessage(content="hello"))

    assert [message.content for message in conversation.history] == ["hello"]


@pytest.mark.unit
def test_history_empty_with_system_context():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="systest")
    )

    history = conversation.history
    assert len(history) == 1
    assert history[0].content == "systest"


@pytest.mark.unit
def test_history_empty_with_empty_content_system_context():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="")
    )

    history = conversation.history
    assert len(history) == 1
    assert history[0].role == "system"
    assert history[0].content == ""


@pytest.mark.unit
def test_system_context_appears_once_in_populated_history():
    conversation = MaxSystemContextConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    conversation.add_messages(
        [
            HumanMessage(content="human1"),
            AgentMessage(content="agent1"),
        ]
    )

    assert [message.content for message in conversation.history] == [
        "systest",
        "human1",
        "agent1",
    ]


@pytest.mark.unit
@pytest.mark.parametrize(
    "system_context",
    [None, SystemMessage(content="systest")],
)
@pytest.mark.parametrize(
    "messages",
    [
        [],
        [HumanMessage(content="human1"), AgentMessage(content="agent1")],
    ],
)
def test_history_serialization_round_trip(system_context, messages):
    conversation = MaxSystemContextConversation(
        system_context=system_context, max_size=4
    )
    conversation.add_messages(messages)

    restored = conversation.model_validate_json(conversation.model_dump_json())

    assert [
        (message.role, message.content) for message in restored.history
    ] == [(message.role, message.content) for message in conversation.history]
