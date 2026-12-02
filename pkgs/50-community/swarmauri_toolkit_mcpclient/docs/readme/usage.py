"""Give a Swarmauri agent access to a remote weather tool."""

from swarmauri_standard.agents.ToolAgent import ToolAgent

from swarmauri_toolkit_mcpclient import MCPToolkit


def ask_weather(llm, conversation):
    """Use a configured tool model and conversation to ask for the weather."""
    with MCPToolkit.connect(
        "https://weather.example.com/mcp",
        allowed_tools={"get_weather"},
    ) as toolkit:
        agent = ToolAgent(llm=llm, conversation=conversation, toolkit=toolkit)
        return agent.exec(
            "What's the weather in Chicago?",
            llm_kwargs={"tool_choice": "auto"},
        )
