import pytest
from swarmauri_agent_supervisor import AgentWorkerDriver
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_executionrecords_default import ExecutionSnapshot


class Worker(AgentBase):
    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        return input_str.binding


@pytest.mark.unit
async def test_worker_rejects_wrong_task_and_released_binding():
    driver = AgentWorkerDriver(worker=Worker())
    driver.bind("task", "inventory", "step")

    def snapshot(task, execution_id="step"):
        return ExecutionSnapshot(
            execution_id,
            task,
            "check",
            state={
                "binding": "inventory",
                "prompt": "check",
                "inputs": {},
                "answers": [],
            },
        )

    with pytest.raises(PermissionError):
        await driver.step(snapshot("other"))
    with pytest.raises(PermissionError):
        await driver.step(snapshot("task", "other-step"))
    assert (await driver.step(snapshot("task"))).result == "inventory"
    driver.release("task", "inventory")
    with pytest.raises(PermissionError):
        await driver.step(snapshot("task"))
