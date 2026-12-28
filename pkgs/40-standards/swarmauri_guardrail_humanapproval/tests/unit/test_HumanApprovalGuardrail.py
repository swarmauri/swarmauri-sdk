import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_humanapproval import HumanApprovalGuardrail

policy = HumanApprovalGuardrail()


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "HumanApprovalGuardrail"
    assert policy.evaluate(
        GuardrailContext("submit", metadata={"human_approved": True})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("submit", input={"human_approved": True})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_executor_checks_approval_callback():
    from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
    from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

    calls = []

    def task():
        calls.append(1)

    executor = ToolExecutorBase(
        policy=ToolExecutionPolicy(guardrails=[policy])
    )
    assert (
        executor.execute(task, {}, context={"human_approved": True}).status
        == "denied"
    )
    executor.policy.require_approval = True
    executor.policy.approval_callback = lambda req: True
    assert executor.execute(task, {}).status == "completed"
    assert calls == [1]
