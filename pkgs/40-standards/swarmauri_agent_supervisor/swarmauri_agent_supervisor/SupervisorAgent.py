"""Assign task-scoped work to SDK agents and coordinate their results."""

from dataclasses import dataclass
from typing import Any, Literal

from pydantic import Field, PrivateAttr
from swarmauri_agent_execution import ExecutionAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_core.agents.IAgent import IAgent
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)


@dataclass(frozen=True)
class Assignment:
    """Worker input limited to declared results and task context."""

    task_id: str
    execution_id: str
    binding: str
    objective: str
    inputs: dict[str, Any]
    answers: tuple[tuple[str, str], ...]


class AgentWorkerDriver(ExecutionDriverBase):
    """Invoke one explicitly assigned SDK agent per execution."""

    type: Literal["AgentWorkerDriver"] = "AgentWorkerDriver"
    worker: IAgent = Field(exclude=True, repr=False)
    _assignments: dict[tuple[str, str], str] = PrivateAttr(
        default_factory=dict
    )

    def bind(self, task_id, binding, execution_id):
        self._assignments[task_id, binding] = execution_id

    def release(self, task_id, binding):
        self._assignments.pop((task_id, binding), None)

    def supports(self):
        return ExecutionCapabilities()

    async def step(self, snapshot):
        state = snapshot.state
        key = (snapshot.task_id, state["binding"])
        if self._assignments.get(key) != snapshot.execution_id:
            raise PermissionError("Worker has no assignment for this task")
        assignment = Assignment(
            snapshot.task_id,
            snapshot.execution_id,
            state["binding"],
            state["prompt"],
            state["inputs"],
            tuple(tuple(pair) for pair in state["answers"]),
        )
        result = await self.worker.aexec(assignment)
        return DriverStep(state, completed=True, result=result)


@ComponentBase.register_type(AgentBase, "SupervisorAgent")
class SupervisorAgent(ExecutionAgent):
    """Assign task-scoped work to SDK agents and coordinate their results."""

    type: Literal["SupervisorAgent"] = "SupervisorAgent"
    workers: dict[str, AgentWorkerDriver] = Field(exclude=True, repr=False)

    def submit(self, objective):
        """Verify all worker registrations before admission."""
        installed = getattr(self.controller, "drivers", {})
        for item in self.bindings:
            for driver in item.drivers:
                if (
                    driver not in self.workers
                    or installed.get(driver) is not self.workers[driver]
                ):
                    raise PermissionError(
                        "Worker must match the configured controller driver"
                    )
        return super().submit(objective)

    def _on_start(self, task_id, target, driver):
        self.workers[driver].bind(
            task_id, target, self._runs[task_id].ids[target]
        )

    def _release(self, task_id):
        for item in self.bindings:
            for driver in item.drivers:
                self.workers[driver].release(task_id, item.name)

    def stop(self, task_id):
        progress = super().stop(task_id)
        self._release(task_id)
        return progress

    async def advance(self, task_id):
        progress = await super().advance(task_id)
        if progress.status in ("completed", "stopped", "failed", "expired"):
            self._release(task_id)
        return progress
