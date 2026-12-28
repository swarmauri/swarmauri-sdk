import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
    PipelineGuardrailContext,
)
from swarmauri_guard_pipeline import PipelineGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "pipeline.execute")


policy = PipelineGuard(pipeline_ids=["daily"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "PipelineGuard"
    assert policy.evaluate(
        PipelineGuardrailContext(
            "pipeline.execute", pipeline_id="daily", task_count=2
        )
    ).allowed
    assert not policy.evaluate(
        PipelineGuardrailContext(
            "pipeline.execute", pipeline_id="other", task_count=1
        )
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(
            PipelineGuardrailContext(
                "unexpected", pipeline_id="daily", task_count=2
            )
        )


@pytest.mark.unit
def test_before_task_dispatch():
    from swarmauri_base.guardrails import GuardrailDenied
    from swarmauri_base.pipelines.PipelineBase import PipelineBase

    calls = []
    pipeline = PipelineBase(guard=policy)
    pipeline.add_task(calls.append, 1)
    with pytest.raises(GuardrailDenied):
        pipeline.execute()
    assert calls == []
    pipeline.guard = PipelineGuard(
        pipeline_ids=[str(pipeline.id)], guardrails=[Check()]
    )
    pipeline.execute()
    assert calls == [1]
