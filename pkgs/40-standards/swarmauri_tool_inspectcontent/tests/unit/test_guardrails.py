"""Enforce configured policies once per public entry point."""

import asyncio
from pathlib import Path
from runpy import run_path
from unittest.mock import Mock, patch

import pytest
from swarmauri_base.guardrails.enforcement import GuardrailDenied
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.guards import IGuard


@pytest.fixture
def tool():
    example = Path(__file__).resolve().parents[2] / "docs/readme/usage.py"
    return run_path(str(example))["tool"]


@pytest.mark.unit
@pytest.mark.parametrize("use_async", [True, False])
def test_guard_denies_before_execution(tool, use_async):
    guard = Mock(spec=IGuard)
    guard.enforce.side_effect = PermissionError("blocked")
    guard.aenforce.side_effect = PermissionError("blocked")
    tool.guard = guard
    with patch.object(type(tool), "_execute") as execute:
        with pytest.raises(PermissionError, match="blocked"):
            if use_async:
                asyncio.run(tool.ainspect())
            else:
                tool()
        execute.assert_not_called()
    assert guard.enforce.call_count + guard.aenforce.call_count == 1


@pytest.mark.unit
@pytest.mark.parametrize("use_async", [True, False])
def test_output_checked_once(tool, use_async):
    admission = Mock(spec=IGuardrail)
    admission.evaluate.return_value = GuardrailResult(True)
    output = Mock(spec=IGuardrail)
    output.evaluate.return_value = GuardrailResult(False, "restricted")
    tool.guardrails = (admission,)
    tool.output_guardrails = (output,)
    with pytest.raises(GuardrailDenied, match="restricted"):
        if use_async:
            asyncio.run(tool.ainspect())
        else:
            tool()
    admission.evaluate.assert_called_once()
    output.evaluate.assert_called_once()
    assert output.evaluate.call_args.args[0].output["status"]
