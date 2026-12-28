from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
    PipelineGuardrailContext,
)
from swarmauri_guard_pipeline import PipelineGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "pipeline.execute")


policy = PipelineGuard(pipeline_ids=["daily"], guardrails=[Check()])

context = PipelineGuardrailContext(
    "pipeline.execute", pipeline_id="other", task_count=1
)
assert not policy.evaluate(context).allowed
