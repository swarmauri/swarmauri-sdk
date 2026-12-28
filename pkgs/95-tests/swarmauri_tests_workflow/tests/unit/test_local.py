import json

from swarmauri_tests_workflow.local import ephemeral_tokens
import pytest


def test_model_roundtrip(document_model_factory):
    model = document_model_factory("doc:123")
    call = model([], [])["tool_calls"][0]["function"]
    assert json.loads(call["arguments"]) == {"resource": "doc:123"}
    answer = model([{"role": "tool", "content": "sample"}], [])
    assert answer["content"].endswith("sample")


@pytest.mark.asyncio
async def test_separate_issuers(workflow_tokens):
    _, kid, _ = workflow_tokens
    assert kid != (await ephemeral_tokens())[1]
