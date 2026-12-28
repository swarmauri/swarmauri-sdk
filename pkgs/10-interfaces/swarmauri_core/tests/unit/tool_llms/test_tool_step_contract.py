import pytest
from swarmauri_core.tool_llms import (
    IToolStepModel,
    IToolStep,
    IToolStepResult,
    IProposedToolCall,
)


@pytest.mark.parametrize(
    "contract", [IToolStepModel, IToolStep, IToolStepResult, IProposedToolCall]
)
def test_tool_step_contracts(contract):
    with pytest.raises(TypeError):
        contract()
