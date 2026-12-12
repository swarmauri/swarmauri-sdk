import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tool_llms.ToolLLMBase import ToolLLMBase

from swarmauri_standard.agents.ToolAgent import ToolAgent
from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.schema_converters.OpenAISchemaConverter import (
    OpenAISchemaConverter,
)
from swarmauri_standard.toolkits.Toolkit import Toolkit
from swarmauri_standard.tools.AdditionTool import AdditionTool


@ComponentBase.register_type(ToolLLMBase, "DeterministicToolLLM")
class DeterministicToolLLM(ToolLLMBase):
    """Offline, deterministic ``ToolLLMBase`` used by these unit tests."""

    name: str = "deterministic-tool-llm"
    allowed_models: list[str] = ["deterministic-tool-llm"]
    BASE_URL: str = "https://deterministic.test/v1/chat/completions"

    def get_schema_converter(self):
        return OpenAISchemaConverter

    def _format_messages(self, messages):
        return [
            message.model_dump(
                include=["content", "role", "name", "tool_call_id"],
                exclude_none=True,
            )
            for message in messages
        ]

    def _reply(self, conversation):
        content = conversation.get_last().content
        conversation.add_message(AgentMessage(content=f"reply: {content}"))
        return conversation

    def predict(self, conversation, toolkit=None, multiturn=True, **kwargs):
        return self._reply(conversation)

    async def apredict(
        self, conversation, toolkit=None, multiturn=True, **kwargs
    ):
        return self._reply(conversation)

    def stream(self, *args, **kwargs):
        raise NotImplementedError

    async def astream(self, *args, **kwargs):
        raise NotImplementedError

    def batch(self, *args, **kwargs):
        raise NotImplementedError

    async def abatch(self, *args, **kwargs):
        raise NotImplementedError


@pytest.fixture
def tool_agent():
    conversation = Conversation()
    toolkit = Toolkit()
    toolkit.add_tool(AdditionTool())

    agent = ToolAgent(
        llm=DeterministicToolLLM(),
        conversation=conversation,
        toolkit=toolkit,
    )
    return agent


@pytest.mark.unit
def test_ubc_resource(tool_agent):
    assert tool_agent.resource == "Agent"


@pytest.mark.unit
def test_ubc_type(tool_agent):
    assert tool_agent.type == "ToolAgent"


@pytest.mark.unit
def test_serialization(tool_agent):
    restored = ToolAgent.model_validate_json(tool_agent.model_dump_json())
    assert restored.id == tool_agent.id
    assert isinstance(restored.llm, DeterministicToolLLM)


@pytest.mark.unit
def test_agent_exec(tool_agent):
    assert tool_agent.exec("Add(512, 671)") == "reply: Add(512, 671)"


@pytest.mark.asyncio
@pytest.mark.unit
async def test_agent_aexec(tool_agent):
    assert await tool_agent.aexec("Hello") == "reply: Hello"
