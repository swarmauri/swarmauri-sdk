import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolconcurrency import ToolConcurrencyGuardrail

policy = ToolConcurrencyGuardrail(max_concurrent=1)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ToolConcurrencyGuardrail"
    assert policy.evaluate(GuardrailContext("tool.execute")).allowed
    assert not policy.evaluate(GuardrailContext("predict")).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_slot_released_on_failure():
    from swarmauri_base.guardrails.enforcement import enforce, tool_scope

    ctx = GuardrailContext("tool.execute")
    with pytest.raises(RuntimeError):
        with tool_scope():
            enforce(policy, ctx)
            assert not policy.evaluate(ctx).allowed
            raise RuntimeError
    assert policy.evaluate(ctx).allowed


@pytest.mark.unit
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_timeout_keeps_running_worker_slot(asynchronous):
    import asyncio
    from threading import Event

    from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
    from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

    executor = ToolExecutorBase(
        policy=ToolExecutionPolicy(guardrails=[policy])
    )
    gate = Event()
    started = Event()

    def slow():
        started.set()
        gate.wait(5)

    dispatch = executor.aexecute if asynchronous else asyncio.to_thread
    try:
        task = asyncio.create_task(
            dispatch(slow, {}, timeout=0.3)
            if asynchronous
            else dispatch(executor.execute, slow, {}, timeout=0.3)
        )
        assert await asyncio.to_thread(started.wait, 2)
        assert (await task).status == "timed_out"
        assert (await executor.aexecute(lambda: 1, {})).status == "denied"
    finally:
        gate.set()
        executor._thread_pool.shutdown()
    assert policy.evaluate(GuardrailContext("tool.execute")).allowed
