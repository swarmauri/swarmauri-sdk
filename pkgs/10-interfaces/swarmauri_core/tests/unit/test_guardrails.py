import pytest
from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)

pytestmark = pytest.mark.unit


def test_decisions():
    assert GuardrailResult(True)
    assert not GuardrailResult(False, "denied")
    with pytest.raises(TypeError):
        GuardrailResult("false")
    with pytest.raises(ValueError):
        GuardrailContext(" ")
    with pytest.raises(TypeError):
        IGuardrail()
