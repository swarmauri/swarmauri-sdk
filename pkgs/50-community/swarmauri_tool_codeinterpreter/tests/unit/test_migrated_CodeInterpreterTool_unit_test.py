import json
import subprocess
from importlib import import_module

import pytest


tool_module = import_module(
    "swarmauri_tool_codeinterpreter.CodeInterpreterTool"
)
Tool = tool_module.CodeInterpreterTool


@pytest.mark.unit
def test_ubc_resource():
    tool = Tool()
    assert tool.resource == "Tool"


@pytest.mark.unit
def test_ubc_type():
    assert Tool().type == "CodeInterpreterTool"


@pytest.mark.unit
def test_initialization():
    tool = Tool()
    assert type(tool.id) is str


@pytest.mark.unit
def test_serialization():
    tool = Tool()
    assert tool.id == Tool.model_validate_json(tool.model_dump_json()).id


@pytest.mark.unit
def test_call(monkeypatch):
    python_code = "print('hello world')"

    expected_output = "hello world\n"
    expected_keys = {"code_output"}

    def isolated_result(command, **kwargs):
        return subprocess.CompletedProcess(
            command,
            0,
            stdout=json.dumps({"status": "ok", "output": expected_output}),
            stderr="",
        )

    monkeypatch.setattr(tool_module.subprocess, "run", isolated_result)

    tool = Tool()

    result = tool(python_code)

    assert isinstance(result, dict), (
        f"Expected dict, but got {type(result).__name__}"
    )
    assert expected_keys.issubset(result.keys()), (
        f"Expected keys {expected_keys} but got {result.keys()}"
    )
    assert isinstance(result.get("code_output"), str), (
        f"Expected str, but got {type(result).__name__}"
    )

    assert result.get("code_output") == expected_output, (
        f"Expected Code Output {expected_output}, but got "
        f"{result.get('code_output')}"
    )


@pytest.mark.unit
def test_untrusted_code_only_reaches_isolated_worker(monkeypatch):
    calls = []

    def isolated_result(command, **kwargs):
        calls.append((command, kwargs))
        return subprocess.CompletedProcess(
            command,
            0,
            stdout=json.dumps({"status": "ok", "output": "contained\n"}),
            stderr="",
        )

    monkeypatch.setattr(tool_module.subprocess, "run", isolated_result)
    user_code = "import os; print(os.environ)"

    assert Tool()(user_code) == {"code_output": "contained\n"}
    command, options = calls[0]

    assert options["input"] == user_code
    assert user_code not in command
    assert options["shell"] is False
    assert {
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit=32",
        "--memory=128m",
        "--memory-swap=128m",
        "--cpus=0.5",
        "--ipc=none",
        "--user=65534:65534",
    }.issubset(command)
    assert not {"--volume", "-v", "--mount"}.intersection(command)


@pytest.mark.unit
def test_worker_error_preserves_result_contract(monkeypatch):
    def isolated_result(command, **kwargs):
        return subprocess.CompletedProcess(
            command,
            0,
            stdout=json.dumps(
                {"status": "error", "output": "execution timed out"}
            ),
            stderr="",
        )

    monkeypatch.setattr(tool_module.subprocess, "run", isolated_result)

    assert Tool()("while True: pass") == {
        "code_output": "An error occurred: execution timed out"
    }


@pytest.mark.unit
@pytest.mark.parametrize(
    "output",
    [
        "\U0001f600" * 11000 + "\n",
        "\x00" * tool_module._MAX_OUTPUT_BYTES,
    ],
)
def test_worker_result_limit_allows_escaped_output(monkeypatch, output):
    def isolated_result(command, **kwargs):
        return subprocess.CompletedProcess(
            command, 0, stdout=json.dumps({"status": "ok", "output": output})
        )

    monkeypatch.setattr(tool_module.subprocess, "run", isolated_result)
    assert Tool().execute_code("pass") == output


@pytest.mark.unit
@pytest.mark.parametrize("status", ["ok", "error"])
def test_worker_result_limit_counts_decoded_utf8(monkeypatch, status):
    output = "\u00e9" * (tool_module._MAX_OUTPUT_BYTES // 2) + "x"

    def isolated_result(command, **kwargs):
        return subprocess.CompletedProcess(
            command,
            0,
            stdout=json.dumps(
                {"status": status, "output": output}, ensure_ascii=False
            ),
        )

    monkeypatch.setattr(tool_module.subprocess, "run", isolated_result)
    assert Tool().execute_code("pass") == (
        "An error occurred: execution output exceeds the result limit"
    )


@pytest.mark.unit
def test_host_timeout_forcibly_removes_worker(monkeypatch):
    calls = []

    def timeout_then_remove(command, **kwargs):
        calls.append(command)
        if command[:2] == ["docker", "run"]:
            raise subprocess.TimeoutExpired(command, kwargs["timeout"])
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(tool_module.subprocess, "run", timeout_then_remove)

    result = Tool()("while True: pass")

    assert result == {"code_output": "An error occurred: execution timed out"}
    container_name = calls[0][calls[0].index("--name") + 1]
    assert calls[1] == [
        "docker",
        "rm",
        "--force",
        "--",
        container_name,
    ]
