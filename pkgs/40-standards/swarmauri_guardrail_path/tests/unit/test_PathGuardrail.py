from pathlib import Path

import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_path import PathGuardrail

root = Path(__file__).resolve().parent

policy = PathGuardrail(allowed_roots=[root])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "PathGuardrail"
    assert policy.evaluate(
        GuardrailContext("tool.execute", input={"path": root / "report.txt"})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("tool.execute", input=root.parent / "other.txt")
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_link_escape(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    try:
        (root / "link").symlink_to(tmp_path, target_is_directory=True)
    except OSError:
        pytest.skip("symlink support unavailable")
    local = PathGuardrail(allowed_roots=[root])
    assert not local.evaluate(
        GuardrailContext("read", input=root / "link" / "other")
    )
