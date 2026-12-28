import asyncio

import pytest
from swarmauri_agent_execution import ExecutionAgent, WorkBinding
from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_decisionrecords_default import Decision
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)
from swarmauri_permission_default import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class Driver(ExecutionDriverBase):
    calls: int = 0

    def supports(self):
        return ExecutionCapabilities()

    async def step(self, snapshot):
        self.calls += 1
        return DriverStep({}, completed=True, result=snapshot.state["prompt"])


@pytest.fixture
def agent(tmp_path):
    tasks = SqliteTaskStore(path=tmp_path / "tasks.db")
    controller = DefaultExecutionController(
        tasks=tasks,
        checkpoints=SqliteRunStore(path=tmp_path / "runs.db"),
        drivers={"local": Driver()},
    )
    return ExecutionAgent(
        manager=DefaultTaskManager(store=tasks, executions=controller),
        controller=controller,
        store=tasks,
        subject="operator",
        tenant="team",
        provider=RuleDecisionProvider(),
        bindings=(
            WorkBinding(
                "review",
                "local",
                Permission("read", "brief", "team"),
                approval=True,
            ),
        ),
    )


@pytest.mark.unit
async def test_pause_invalidates_approval_and_resume_cannot_dispatch(agent):
    task = agent.submit("preview")
    old = (await agent.run(task)).pending
    agent.pause(task)
    assert (await agent.advance(task)).status == "paused"
    agent.resume(task)
    current = (await agent.run(task)).pending
    with pytest.raises(ValueError):
        agent.respond(task, old.interaction_id, True)
    with pytest.raises(ValueError):
        agent.respond(task, current.interaction_id, "yes")
    agent.respond(task, current.interaction_id, True)
    with pytest.raises(ValueError):
        agent.respond(task, current.interaction_id, True)
    assert agent.controller.drivers["local"].calls == 0
    assert (await agent.run(task)).results == {"review": "preview"}
    assert agent.controller.drivers["local"].calls == 1


@pytest.mark.unit
async def test_denial_and_task_isolation(agent):
    task = agent.submit("preview")
    gate = (await agent.run(task)).pending
    with pytest.raises(PermissionError):
        agent.respond("foreign", gate.interaction_id, True)
    assert agent.respond(task, gate.interaction_id, False).status == "stopped"
    assert (await agent.run(task)).status == "stopped"
    assert agent.controller.drivers["local"].calls == 0


@pytest.mark.unit
async def test_unknown_target_and_premature_completion(agent):
    task = agent.submit("preview")
    for d in (
        Decision("advance", "foreign"),
        Decision("complete"),
        Decision("approve", "review"),
    ):
        agent.provider = RuleDecisionProvider(rules=(lambda obs: d,))
        with pytest.raises(PermissionError):
            await agent.advance(task)
    assert agent.status(task).states == {"review": "new"}


@pytest.mark.unit
async def test_agent_can_pause_and_resume_bound_execution(agent):
    task = agent.submit("preview")
    await agent.advance(task)
    for command, status in [("pause", "paused"), ("resume", "ready")]:
        agent.provider = RuleDecisionProvider(
            rules=(lambda obs: Decision(command, "review"),)
        )
        assert (await agent.advance(task)).states["review"] == status


@pytest.mark.unit
async def test_human_pause_wins_during_planning(agent):
    from swarmauri_core.decisions import IDecisionProvider

    entered = asyncio.Event()
    release = asyncio.Event()

    class Slow(IDecisionProvider):
        async def decide(self, view):
            entered.set()
            await release.wait()
            return Decision("start", "review")

    agent.provider = Slow()
    task = agent.submit("preview")
    future = asyncio.create_task(agent.advance(task))
    await asyncio.wait_for(entered.wait(), 5)
    with pytest.raises(RuntimeError):
        await agent.advance(task)
    agent.pause(task)
    release.set()
    assert (await future).status == "paused"
    assert agent.status(task).states == {"review": "new"}
