import pytest
from swarmauri_agent_runner import AgentRunner, SqliteRunStore
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import GuardrailResult

pytestmark = pytest.mark.unit


class Check(IGuardrail):
    def __init__(self, operation):
        self.operation = operation

    def evaluate(self, context):
        assert context.operation == self.operation
        assert context.metadata["elapsed_seconds"] >= 0
        return GuardrailResult(context.metadata["iteration"] <= 1)


@pytest.mark.parametrize(
    "key,op", [("guardrails", "agent.step"), ("model_guardrails", "predict")]
)
def test_checkpoint_preserves_limit(tmp_path, key, op):
    calls = []

    def model(messages, tools):
        calls.append(messages)
        return {
            "role": "assistant",
            "tool_calls": [
                {
                    "id": "one",
                    "function": {"name": "unknown", "arguments": "{}"},
                }
            ],
        }

    def create():
        return AgentRunner(
            model,
            SqliteRunStore(tmp_path / "run.db"),
            max_steps=1,
            **{key: [Check(op)]},
        )

    first = create().start("hello")
    assert first.iterations == 1
    with pytest.raises(GuardrailDenied):
        create().advance(first.run_id)
    assert len(calls) == 1
