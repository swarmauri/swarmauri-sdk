import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
    WorkflowGuardrailContext,
)
from swarmauri_guard_workflow import WorkflowGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "workflow.step")


policy = WorkflowGuard(drivers=["local"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "WorkflowGuard"
    assert policy.evaluate(
        WorkflowGuardrailContext(
            "workflow.step", execution_id="run1", driver="local", revision=0
        )
    ).allowed
    assert not policy.evaluate(
        WorkflowGuardrailContext(
            "workflow.step", execution_id="run1", driver="other", revision=0
        )
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(
            WorkflowGuardrailContext(
                "unexpected", execution_id="run1", driver="local", revision=0
            )
        )


@pytest.mark.unit
async def test_step_checks_the_snapshot():
    from swarmauri_base.executions.ExecutionDriverBase import (
        ExecutionDriverBase,
    )
    from swarmauri_base.guardrails import GuardrailDenied
    from swarmauri_executionrecords_default import ExecutionSnapshot

    class Driver(ExecutionDriverBase):
        def supports(self):
            return None

        async def step(self, snapshot):
            return snapshot.revision

    driver = Driver(guard=policy)
    assert await driver.step(ExecutionSnapshot("e", "t", "local")) == 0
    with pytest.raises(GuardrailDenied):
        await driver.step(snapshot=ExecutionSnapshot("e", "t", "remote"))
