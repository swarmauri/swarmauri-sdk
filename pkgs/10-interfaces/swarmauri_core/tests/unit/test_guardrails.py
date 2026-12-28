import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.guards import IGuard


@pytest.mark.unit
@pytest.mark.parametrize("contract", [IGuardrail, IGuard])
def test_guard_contracts_are_abstract(contract):
    with pytest.raises(TypeError):
        contract()
