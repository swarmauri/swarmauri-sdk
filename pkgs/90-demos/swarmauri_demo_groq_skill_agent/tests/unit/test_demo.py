import json
import sys
import httpx
import pytest
from swarmauri_demo_groq_skill_agent.demo import main


def test_requires_credential(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(SystemExit, match="GROQ_API_KEY"):
        main()


def test_local_skill(monkeypatch, capsys):
    calls = []

    def reply(request):
        payload = json.loads(request.content)
        calls.append(payload)
        if len(calls) == 1:
            name = payload["tools"][0]["function"]["name"]
            assert name == "SkillExecutionTool"
            arguments = {
                "skill_name": "groq-proof",
                "commands": [[sys.executable, "scripts/record.py"]],
            }
            message = {
                "role": "assistant",
                "content": None,
                "tool_calls": [
                    {
                        "id": "proof",
                        "type": "function",
                        "function": {
                            "name": name,
                            "arguments": json.dumps(arguments),
                        },
                    }
                ],
            }
        else:
            result = payload["messages"][-1]
            assert result["role"] == "tool"
            assert "skill-executed" in result["content"]
            message = {"role": "assistant", "content": "Recorded"}
        return httpx.Response(200, json={"choices": [{"message": message}]})

    monkeypatch.setenv("GROQ_API_KEY", "offline")
    client = httpx.Client
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: client(transport=httpx.MockTransport(reply), **kw),
    )
    assert main() == 0
    assert len(calls) == 2
    assert json.loads(capsys.readouterr().out)["skill_command_executed"]
