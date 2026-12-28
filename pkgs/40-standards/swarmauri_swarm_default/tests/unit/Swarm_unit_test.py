import asyncio
import json
from typing import Any

import pytest
from pydantic import BaseModel
from swarmauri_base.swarms.SwarmBase import SwarmStatus

from swarmauri_swarm_default import Swarm


class MockAgent(BaseModel):
    async def process(self, task: Any, **kwargs) -> str:
        if task == "fail":
            raise Exception("Task failed")
        return f"Processed {task}"


@pytest.fixture
def swarm():
    return Swarm(
        agent_class=MockAgent,
        num_agents=3,
        agent_timeout=0.5,
        max_retries=2,
    )


@pytest.mark.unit
def test_ubc_resource(swarm):
    assert swarm.resource == "Swarm"


@pytest.mark.unit
def test_ubc_type(swarm):
    assert swarm.type == "Swarm"


@pytest.mark.unit
def test_serialization(swarm):
    # Rebind the local worker class explicitly. JSON must never import code.
    payload = json.loads(swarm.model_dump_json())
    assert "agent_class" not in payload
    assert swarm.id == Swarm(agent_class=MockAgent, **payload).id


@pytest.mark.asyncio
async def test_swarm_initialization(swarm):
    assert len(swarm.agents) == 3
    assert swarm.queue_size == 0
    assert all(
        s == SwarmStatus.IDLE for s in swarm.get_swarm_status().values()
    )


@pytest.mark.asyncio
async def test_single_task_execution(swarm):
    results = await swarm.exec("task1")
    assert len(results) == 1
    assert results[0]["status"] == SwarmStatus.COMPLETED
    assert results[0]["result"] == "Processed task1"
    assert "agent_id" in results[0]


@pytest.mark.asyncio
async def test_multiple_tasks_execution(swarm):
    tasks = ["task1", "task2", "task3"]
    results = await swarm.exec(tasks)
    assert len(results) == 3
    assert all(r["status"] == SwarmStatus.COMPLETED for r in results)
    assert all("Processed" in r["result"] for r in results)


@pytest.mark.asyncio
async def test_failed_task_handling(swarm):
    results = await swarm.exec("fail")
    assert len(results) == 1
    assert results[0]["status"] == SwarmStatus.FAILED
    assert "error" in results[0]


@pytest.mark.asyncio(loop_scope="session")
async def test_swarm_status_changes(swarm):
    # Create tasks
    tasks = ["task1"] * 3

    # Start execution
    task_future = asyncio.create_task(swarm.exec(tasks))

    # Wait briefly for tasks to start
    await asyncio.sleep(0.1)

    # Check intermediate status
    status = swarm.get_swarm_status()
    assert any(
        s in [SwarmStatus.WORKING, SwarmStatus.COMPLETED]
        for s in status.values()
    )

    # Wait for completion with timeout
    try:
        results = await asyncio.wait_for(task_future, timeout=2.0)
        assert len(results) == len(tasks)
        assert all(r["status"] == SwarmStatus.COMPLETED for r in results)
    except asyncio.TimeoutError:
        task_future.cancel()
        raise


@pytest.mark.unit
@pytest.mark.asyncio
async def test_bounded_queue_reuse_and_zero_retries():
    worker = Swarm(
        agent_class=MockAgent, num_agents=1, max_queue_size=1, max_retries=0
    )
    for _ in range(2):
        results = await asyncio.wait_for(worker.exec(["a", "fail", "b"]), 2)
        assert [r.get("result") for r in results] == [
            "Processed a",
            None,
            "Processed b",
        ]
        assert results[1]["status"] == SwarmStatus.FAILED
        assert worker.queue_size == 0


@pytest.mark.unit
@pytest.mark.asyncio
async def test_cancellation_drains_queue():
    started = asyncio.Event()

    class Worker:
        async def process(self, task, **kwargs):
            if task == "block":
                started.set()
                await asyncio.Event().wait()
            return task

    swarm = Swarm(agent_class=Worker, num_agents=1, max_queue_size=1)
    job = asyncio.create_task(swarm.exec(["block", "a", "b"]))
    await asyncio.wait_for(started.wait(), 2)
    job.cancel()
    with pytest.raises(asyncio.CancelledError):
        await job
    assert swarm.queue_size == 0
    assert (await swarm.exec("again"))[0]["result"] == "again"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_timeout_retries_and_sdk_dispatch():
    from swarmauri_base.agents.AgentBase import AgentBase

    class Worker(AgentBase):
        llm: None = None
        attempts: int = 0

        def exec(self, input_data="", llm_kwargs=None):
            return input_data

        async def aexec(self, input_str="", llm_kwargs=None):
            self.attempts += 1
            if self.attempts == 1:
                raise asyncio.TimeoutError
            return input_str

    swarm = Swarm(agent_class=Worker, num_agents=1, max_retries=1)
    assert (await swarm.exec("request"))[0]["result"] == "request"
    assert swarm.agents[0].attempts == 2
