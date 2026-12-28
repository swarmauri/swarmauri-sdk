from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
    ModelGuardrailContext,
)
from swarmauri_guard_model import ModelGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "predict")


policy = ModelGuard(model_names=["local"], guardrails=[Check()])

context = ModelGuardrailContext("predict", model_name="other")
assert not policy.evaluate(context).allowed
