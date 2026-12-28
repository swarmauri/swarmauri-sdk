"""Exercise tool boundaries without a model download."""

import json

import pytest
from jsonschema import ValidationError
from swarmauri_standard.toolkits.Toolkit import Toolkit
from swarmauri_standard.tool_llms.ToolLLM import ToolLLM
from swarmauri_standard.agents.ToolAgent import ToolAgent
from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.tools.AdditionTool import AdditionTool


def call(arguments='{"x": 1, "y": 2}', name="AdditionTool"):
    return {
        "id": "n1",
        "type": "function",
        "function": {"name": name, "arguments": arguments},
    }


def setup_agent(turns, **kwargs):
    sent = []

    class Inference:
        def complete(self, payload, *, headers):
            sent.append(payload)
            return turns.pop(0)

        async def acomplete(self, payload, *, headers):
            return self.complete(payload, headers=headers)

    model = ToolLLM(
        name="local",
        allowed_models=["local"],
        inference=Inference(),
        max_tool_calls=1,
        **kwargs,
    )
    return ToolAgent(
        conversation=Conversation(),
        llm=model,
        toolkit=Toolkit(tools={"AdditionTool": AdditionTool()}),
    ), sent


@pytest.mark.unit
def test_sync_tool_turn():
    agent, sent = setup_agent(
        [{"tool_calls": [call()]}, {"content": "3"}], tool_choice="required"
    )
    assert agent.exec("add 1 and 2") == "3"
    assert sent[0]["tools"][0]["function"]["name"] == "AdditionTool"
    assert sent[0]["tool_choice"] == "required"
    assert sent[1]["messages"][-1] == {
        "role": "tool",
        "name": "AdditionTool",
        "tool_call_id": "n1",
        "content": '{"sum": "3"}',
    }
    assert "tools" not in sent[1]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_async_answer():
    agent, sent = setup_agent([{"content": "direct"}])
    assert await agent.aexec("hello") == "direct"
    assert len(sent) == 1


@pytest.mark.unit
@pytest.mark.parametrize(
    "calls,error",
    [
        ([], ValueError),
        ([call(), call()], ValueError),
        ([call(name="Other")], ValueError),
        ([call("broken")], ValueError),
        ([call("[]")], ValueError),
        ([call('{"x": 1, "y": 2, "grant_id": "x"}')], ValidationError),
        ([call('{"x": "wrong", "y": 2}')], ValidationError),
    ],
)
def test_refuses_invalid_calls(calls, error):
    agent, sent = setup_agent([{"tool_calls": calls}], tool_choice="required")
    with pytest.raises(error):
        agent.exec("add")
    assert len(sent) == 1


@pytest.mark.unit
def test_second_call_blocked():
    agent, sent = setup_agent([{"tool_calls": [call()]} for _ in range(2)])
    with pytest.raises(ValueError, match="final text"):
        agent.exec("add")
    assert len(sent) == 2


@pytest.mark.unit
@pytest.mark.asyncio
async def test_async_tool_denial_stops_inference(monkeypatch):
    async def deny(self, x, y):
        raise PermissionError("host denied")

    monkeypatch.setattr(AdditionTool, "__call__", deny)
    agent, sent = setup_agent([{"tool_calls": [call()]}])
    with pytest.raises(PermissionError, match="host denied"):
        await agent.aexec("add")
    assert len(sent) == 1


@pytest.mark.unit
@pytest.mark.asyncio
async def test_async_tool_result_and_client_privacy(monkeypatch):
    async def add(self, x, y):
        return x + y

    monkeypatch.setattr(AdditionTool, "__call__", add)
    agent, sent = setup_agent(
        [{"tool_calls": [call()]}, {"content": "3"}],
        api_key="example-only",
    )
    assert await agent.aexec("add") == "3"
    assert sent[1]["messages"][-1]["content"] == "3"
    assert "inference" not in agent.llm.model_dump()
    assert "example-only" not in json.dumps(sent)
