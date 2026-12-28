from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
    ModelProviderGuardrailContext,
)
from swarmauri_guard_modelprovider import ModelProviderGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(
            context.operation == "provider.prepare_connection"
        )


policy = ModelProviderGuard(provider_names=["local"], guardrails=[Check()])

context = ModelProviderGuardrailContext(
    "provider.prepare_connection", provider_name="other", capability="chat"
)
assert not policy.evaluate(context).allowed
