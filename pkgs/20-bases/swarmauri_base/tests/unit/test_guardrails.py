import pytest
from swarmauri_base.guardrails import GuardrailBase


@pytest.mark.unit
def test_guardrail_requires_evaluate():
    with pytest.raises(TypeError):
        GuardrailBase()
