"""Assign task-scoped work to SDK agents and coordinate their results."""

from dataclasses import dataclass
from typing import Any, Literal

from pydantic import Field, PrivateAttr
from swarmauri_agent_execution import ExecutionAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_core.agents.IAgent import IAgent
from swarmauri_core.executions import DriverStep, ExecutionCapabilities


@dataclass(frozen=True)
class Assignment:
    """Worker input with only declared upstream outputs and no controller credentials."""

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
    _assignments: set[tuple[str, str]] = PrivateAttr(default_factory=set)

    def bind(self, task_id, binding):
        self._assignments.add((task_id, binding))

    def release(self, task_id, binding):
        self._assignments.discard((task_id, binding))

    def supports(self):
        return ExecutionCapabilities()

    async def step(self, snapshot):
        state = snapshot.state
        key = (snapshot.task_id, state["binding"])
        if key not in self._assignments:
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
        """Bind approved workers to this task before proposing any transitions."""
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
        self.workers[driver].bind(task_id, target)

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
