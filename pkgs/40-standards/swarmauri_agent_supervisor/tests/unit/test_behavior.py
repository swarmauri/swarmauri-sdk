import subprocess
import sys
from pathlib import Path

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


@pytest.mark.unit
@pytest.mark.parametrize(
    "args,asked", [(["--deny"], True), (["--stock", "1"], False)]
)
def test_rejection_or_insufficient_stock_blocks_packing(args, asked):
    script = Path(__file__).parents[2] / "docs/readme/usage.py"
    run = subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    assert "Inventory worker" in run.stdout
    assert "Packing worker" not in run.stdout
    assert ("approve Allow" in run.stdout) == asked
    assert run.stdout.strip().endswith("stopped")


@pytest.mark.unit
def test_supervisor_routes_last_units_to_reservation():
    script = Path(__file__).parents[2] / "docs/readme/usage.py"
    run = subprocess.run(
        [sys.executable, str(script), "--stock", "3"],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    assert "Reservation worker" in run.stdout
    assert "Packing worker" not in run.stdout
    assert "Decision start fulfill reserve" in run.stdout
    assert run.stdout.strip().endswith("completed")
