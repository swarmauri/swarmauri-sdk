"""Exercise discovery and execution against the MCP Python server."""

import asyncio
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time

import httpx
import pytest
from mcp import StdioServerParameters

from swarmauri_toolkit_mcpclient import MCPToolkit

pytestmark = pytest.mark.i9n
SERVER = Path(__file__).with_name("fixture_server.py")


@pytest.fixture
def server():
    # MCP filters the loader path needed by setup-python's libpython.
    env = {}
    if "LD_LIBRARY_PATH" in os.environ:
        env["LD_LIBRARY_PATH"] = os.environ["LD_LIBRARY_PATH"]
    return StdioServerParameters(
        command=sys.executable, args=[str(SERVER)], env=env
    )


def test_stdio_session_and_async_call(server):
    with MCPToolkit.connect(server) as toolkit:
        assert set(toolkit.tools) == {"sum_values", "fail"}
        tool = toolkit.get_tool_by_name("sum_values")
        assert tool.input_schema["properties"]["values"]["items"] == {
            "type": "integer"
        }
        assert tool.parameters[0].required
        assert tool(values=[2, 3])["structuredContent"] == {"total": 5}
        assert asyncio.run(tool.acall(values=[4, 5]))["structuredContent"] == {
            "total": 9
        }
        result = toolkit.get_tool_by_name("fail")()
        assert result["isError"]
        assert "example MCP failure" in result["content"][0]["text"]

    with pytest.raises(RuntimeError):
        tool(values=[1])


def test_http_session_respects_allowlist():
    with socket.socket() as address:
        address.bind(("127.0.0.1", 0))
        port = address.getsockname()[1]

    with subprocess.Popen([sys.executable, str(SERVER), str(port)]) as server:
        try:
            deadline = time.monotonic() + 10
            while True:
                try:
                    with socket.create_connection(
                        ("127.0.0.1", port), timeout=0.1
                    ):
                        break
                except OSError:
                    if (
                        server.poll() is not None
                        or time.monotonic() >= deadline
                    ):
                        raise
                    time.sleep(0.05)
            with MCPToolkit.connect(
                f"http://127.0.0.1:{port}/mcp", allowed_tools={"sum_values"}
            ) as toolkit:
                assert set(toolkit.tools) == {"sum_values"}
                result = toolkit.get_tool_by_name("sum_values")(values=[2, 4])
                assert result["structuredContent"] == {"total": 6}
        finally:
            server.terminate()


def test_tool_agent_calls_discovered_tool(monkeypatch, server):
    if sys.version_info < (3, 11):
        pytest.skip("The standard agent package requires Python 3.11 or later")
    from swarmauri_standard.agents.ToolAgent import ToolAgent
    from swarmauri_standard.conversations.Conversation import Conversation
    from swarmauri_standard.tool_llms.OpenAIToolModel import OpenAIToolModel

    def model_response(client, url, *, headers, json):
        if "tools" in json:
            schema = json["tools"][0]["function"]["parameters"]
            assert schema["properties"]["values"]["items"] == {
                "type": "integer"
            }
            message = {
                "role": "assistant",
                "tool_calls": [
                    {
                        "id": "add",
                        "type": "function",
                        "function": {
                            "name": "sum_values",
                            "arguments": '{"values": [2, 5]}',
                        },
                    }
                ],
            }
        else:
            assert '"total": 7' in json["messages"][-1]["content"]
            message = {"role": "assistant", "content": "The total is 7."}
        return httpx.Response(
            200,
            json={"choices": [{"message": message}]},
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr(httpx.Client, "post", model_response)
    with MCPToolkit.connect(server, allowed_tools={"sum_values"}) as toolkit:
        agent = ToolAgent(
            llm=OpenAIToolModel(api_key="test"),
            conversation=Conversation(),
            toolkit=toolkit,
        )
        answer = agent.exec("Add 2 and 5.", llm_kwargs={"tool_choice": "auto"})
        assert answer == "The total is 7."
        result = json.loads(agent.get_tool_message_content()[0])
        assert result["structuredContent"] == {"total": 7}


def test_unknown_allowlist_entry_raises_value_error(server):
    with pytest.raises(ValueError, match="MCP tools not found: missing"):
        with MCPToolkit.connect(server, allowed_tools={"missing"}):
            pytest.fail(
                "Connection yielded a toolkit with an unknown allowed tool"
            )
