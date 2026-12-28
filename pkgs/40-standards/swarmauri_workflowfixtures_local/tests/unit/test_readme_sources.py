import asyncio
import json
import subprocess
import sys
from pathlib import Path
from importlib.metadata import version

from swarmauri_workflowfixtures_local import (
    ScriptedDocumentModel,
    ephemeral_tokens,
)


def test_offline_model():
    assert version("swarmauri_workflowfixtures_local") == "0.1.0"
    model = ScriptedDocumentModel("doc:123")
    call = model([], [])["tool_calls"][0]["function"]
    assert json.loads(call["arguments"]) == {"resource": "doc:123"}
    result = model([{"role": "tool", "content": "sample"}], [])
    assert result["content"].endswith("sample")


def test_independent_keys():
    assert (
        asyncio.run(ephemeral_tokens())[1]
        != asyncio.run(ephemeral_tokens())[1]
    )


def test_readme():
    for script in ("quick_start.py", "usage.py"):
        path = Path(__file__).parents[2] / "docs/readme" / script
        subprocess.run([sys.executable, str(path)], check=True)
