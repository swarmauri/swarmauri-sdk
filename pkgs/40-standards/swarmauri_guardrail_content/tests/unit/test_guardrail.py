from pydantic import Field
from swarmauri_modelcapabilities_default import ModelCapabilities
import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_content import ContentGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = ContentGuardrail(blocked_terms=["private"])
    restored = ContentGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext("tool.execute", input={"text": "public"})
    )
    assert not restored.evaluate(
        GuardrailContext("tool.execute", input=["PRIVATE"])
    )


def test_nested_content():
    guard = ContentGuardrail(blocked_terms=["private"])
    assert not guard.evaluate(
        GuardrailContext("predict", input=[{"content": "Private"}])
    )


def test_stream_output():
    from swarmauri_base.guardrails import GuardrailDenied
    from swarmauri_base.models.ModelBase import ModelBase

    class Provider(ModelBase):
        capabilities: ModelCapabilities = Field(
            default_factory=ModelCapabilities
        )

        def stream(self, prompt):
            yield "priv"
            yield "ate"

    guard = ContentGuardrail(blocked_terms=["private"])
    stream = Provider(output_guardrails=[guard]).stream("ok")
    assert next(stream) == "priv"
    with pytest.raises(GuardrailDenied):
        next(stream)
