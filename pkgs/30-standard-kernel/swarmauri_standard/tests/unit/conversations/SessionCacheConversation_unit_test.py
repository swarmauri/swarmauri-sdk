import pytest
from pydantic import ValidationError
from swarmauri_base.ComponentBase import ResourceTypes

from swarmauri_standard.conversations.SessionCacheConversation import (
    SessionCacheConversation,
)
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.messages.FunctionMessage import FunctionMessage
from swarmauri_standard.messages.HumanMessage import HumanMessage
from swarmauri_standard.messages.SystemMessage import SystemMessage


@pytest.mark.unit
def test_ubc_resource():
    conversation = SessionCacheConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    assert conversation.resource == ResourceTypes.CONVERSATION


@pytest.mark.unit
def test_ubc_type():
    conversation = SessionCacheConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    assert conversation.type == "SessionCacheConversation"


@pytest.mark.unit
def test_serialization():
    conversation = SessionCacheConversation(
        system_context=SystemMessage(content="systest"), max_size=4
    )
    assert (
        conversation.id
        == SessionCacheConversation.model_validate_json(
            conversation.model_dump_json()
        ).id
    )


@pytest.mark.unit
def test_standard_alternating_agent_ending():
    def test(max_size):
        conv = SessionCacheConversation(
            system_context=SystemMessage(content="systest"), max_size=max_size
        )
        conv.add_message(HumanMessage(content="human"))
        conv.add_message(AgentMessage(content="agent"))
        conv.add_message(HumanMessage(content="human2"))
        conv.add_message(AgentMessage(content="agent2"))
        conv.add_message(HumanMessage(content="human3"))
        conv.add_message(AgentMessage(content="agent3"))
        conv.add_message(HumanMessage(content="human4"))
        conv.add_message(AgentMessage(content="agent4"))
        assert conv.history[0].content == "systest"
        if max_size > 1:
            assert conv.history[1].role != "human"
        if not max_size % 2 and max_size == 2:
            assert conv.history[1].content == "human4"
            assert conv.history[2].content == "agent4"
        if not max_size % 2 and max_size == 4:
            assert conv.history[1].content == "human3"
            assert conv.history[2].content == "agent3"
            assert conv.history[3].content == "human4"
            assert conv.history[4].content == "agent4"
        if not max_size % 2 and max_size == 6:
            assert conv.history[1].content == "human2"
            assert conv.history[2].content == "agent2"
            assert conv.history[3].content == "human3"
            assert conv.history[4].content == "agent3"
            assert conv.history[5].content == "human4"
            assert conv.history[6].content == "agent4"

    for max_size in range(2, 7, 1):
        test(max_size)


@pytest.mark.unit
def test_standard_alternating_human_ending():
    def test(max_size):
        conv = SessionCacheConversation(
            system_context=SystemMessage(content="systest"), max_size=max_size
        )
        conv.add_message(HumanMessage(content="human"))
        conv.add_message(AgentMessage(content="agent"))
        conv.add_message(HumanMessage(content="human2"))
        conv.add_message(AgentMessage(content="agent2"))
        conv.add_message(HumanMessage(content="human3"))
        conv.add_message(AgentMessage(content="agent3"))

        assert conv.history[0].content == "systest"
        if max_size > 1:
            assert conv.history[1].role != "human"

        if not max_size % 2 and max_size == 2:
            assert conv.history[1].content == "human3"

        if not max_size % 2 and max_size == 4:
            assert conv.history[1].content == "human2"
            assert conv.history[2].content == "agent2"
            assert conv.history[3].content == "human3"
            assert conv.history[4].content == "agent3"
        if max_size == 5:
            assert conv.history[1].content == "human2"
            assert conv.history[2].content == "agent2"
            assert conv.history[3].content == "human3"
            assert conv.history[4].content == "agent3"
        if not max_size % 2 and max_size == 6:
            assert conv.history[1].content == "human"
            assert conv.history[2].content == "agent"
            assert conv.history[3].content == "human2"
            assert conv.history[4].content == "agent2"
            assert conv.history[5].content == "human3"
            assert conv.history[6].content == "agent3"

    for max_size in range(2, 7, 1):
        test(max_size)


@pytest.mark.unit
def test_agent_message_first():
    def test(max_size):
        conv = SessionCacheConversation(
            system_context=SystemMessage(content="systest"), max_size=max_size
        )
        try:
            conv.add_message(AgentMessage(content="agent"))
        except Exception as e:
            assert (
                str(e)
                == "The first message in the history must be an HumanMessage."
            )

    for max_size in range(2, 7, 1):
        test(max_size)


@pytest.mark.unit
def test_consecutive_human_messages():
    def test(max_size):
        conv = SessionCacheConversation(
            system_context=SystemMessage(content="systest"), max_size=max_size
        )
        try:
            conv.add_message(HumanMessage(content="human"))
            conv.add_message(AgentMessage(content="agent"))
            conv.add_message(HumanMessage(content="human"))
            conv.add_message(HumanMessage(content="human"))
        except Exception as e:
            assert str(e) == "Cannot have two repeating HumanMessages."

    for max_size in range(2, 7, 1):
        test(max_size)


@pytest.mark.unit
def test_add_messages():
    conversation = SessionCacheConversation(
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
    assert conversation.history[1].content == "human1"
    assert conversation.history[2].content == "agent1"
    assert conversation.history[3].content == "human2"
    assert conversation.history[4].content == "agent2"


@pytest.mark.unit
def test_session_max_size_zero_is_empty_without_clearing_history():
    conversation = SessionCacheConversation(session_max_size=0)
    conversation.add_message(HumanMessage(content="hello"))
    conversation.add_message(AgentMessage(content="hi"))
    conversation.add_message(HumanMessage(content="bye"))

    assert len(conversation.session) == 0
    assert conversation.session_to_dict() == []
    assert conversation.get_last().content == "bye"


def _three_message_conversation(**kwargs):
    conversation = SessionCacheConversation(**kwargs)
    conversation.add_message(HumanMessage(content="human1"))
    conversation.add_message(AgentMessage(content="agent1"))
    conversation.add_message(HumanMessage(content="human2"))
    return conversation


@pytest.mark.unit
def test_session_default_inherits_max_size():
    conversation = _three_message_conversation(max_size=2)
    assert conversation.session_max_size == 2
    assert [m.content for m in conversation.session] == ["agent1", "human2"]


@pytest.mark.unit
def test_session_explicit_minus_one_inherits_max_size():
    conversation = _three_message_conversation(max_size=2, session_max_size=-1)
    assert conversation.session_max_size == 2
    assert [m.content for m in conversation.session] == ["agent1", "human2"]


@pytest.mark.unit
def test_session_size_one_returns_most_recent_message():
    conversation = _three_message_conversation(max_size=2, session_max_size=1)
    assert [m.content for m in conversation.session] == ["human2"]
    assert conversation.session_to_dict() == [
        {"role": "user", "content": "human2"}
    ]


@pytest.mark.unit
def test_session_size_longer_than_history_returns_all_in_order():
    conversation = _three_message_conversation(max_size=2, session_max_size=5)
    assert [m.content for m in conversation.session] == [
        "human1",
        "agent1",
        "human2",
    ]
    assert [d["content"] for d in conversation.session_to_dict()] == [
        "human1",
        "agent1",
        "human2",
    ]


@pytest.mark.unit
def test_session_size_below_minus_one_is_rejected_at_construction():
    with pytest.raises(ValidationError):
        SessionCacheConversation(session_max_size=-2)


@pytest.mark.unit
def test_history_includes_function_messages():
    conversation = SessionCacheConversation(max_size=4)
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
    assert function_message in conversation.session
    assert conversation.history[-1].content == "The answer is three"


@pytest.mark.unit
def test_add_system_message_raises_value_error():
    conversation = SessionCacheConversation(max_size=4)

    with pytest.raises(
        ValueError,
        match="System context cannot be set through this method on "
        "SessionCacheConversation.",
    ):
        conversation.add_message(SystemMessage(content="systest"))
