"""Coordinate bounded task decisions, checkpoints and human review."""

import asyncio
import json
import time
from dataclasses import dataclass, field
from typing import Any, Literal
from uuid import uuid4

from pydantic import Field, PrivateAttr
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.agents.ExecutionAgentBase import ExecutionAgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import (
    Decision,
    DecisionObservation,
    PendingInteraction,
)
from swarmauri_core.decisions import IDecisionProvider
from swarmauri_core.executions import IExecutionController
from swarmauri_base.permissions import Permission
from swarmauri_core.skills.ISkill import ISkill
from swarmauri_core.tasks import ITaskManager, ITaskStore


@dataclass(frozen=True)
class WorkBinding:
    """A permitted driver whose prerequisites appear earlier."""

    name: str
    driver: str
    permission: Permission
    after: tuple[str, ...] = ()
    approval: bool = False
    alternatives: tuple[str, ...] = ()

    @property
    def drivers(self):
        return (self.driver, *self.alternatives)


@dataclass(frozen=True)
class Progress:
    """Report local progress separately from task admission."""

    task_id: str
    status: str
    states: dict[str, str]
    results: dict[str, Any]
    pending: PendingInteraction | None
    history: tuple[Decision, ...]


@dataclass
class _Run:
    objective: str
    ids: dict[str, str] = field(default_factory=dict)
    history: list[Decision] = field(default_factory=list)
    answers: list[tuple[str, str]] = field(default_factory=list)
    pending: PendingInteraction | None = None
    approved: PendingInteraction | None = None
    done: bool = False
    busy: bool = False


@ComponentBase.register_type(AgentBase, "ExecutionAgent")
class ExecutionAgent(ExecutionAgentBase):
    """Coordinate bounded task decisions, checkpoints and human review."""

    type: Literal["ExecutionAgent"] = "ExecutionAgent"
    manager: ITaskManager = Field(exclude=True, repr=False)
    controller: IExecutionController = Field(exclude=True, repr=False)
    store: ITaskStore = Field(exclude=True, repr=False)
    provider: IDecisionProvider = Field(exclude=True, repr=False)
    subject: str = Field(min_length=1, frozen=True)
    tenant: str = Field(min_length=1, frozen=True)
    bindings: tuple[WorkBinding, ...] = Field(min_length=1, frozen=True)
    skills: tuple[ISkill, ...] = Field(default=(), exclude=True)
    lifetime: int = Field(default=600, gt=0)
    _runs: dict[str, _Run] = PrivateAttr(default_factory=dict)

    def exec(self, input_str="", llm_kwargs=None):
        return asyncio.run(self.aexec(input_str, llm_kwargs))

    async def aexec(self, input_str="", llm_kwargs=None):
        if llm_kwargs:
            raise ValueError("Configure the decision provider directly")
        return await self.run(self.submit(input_str))

    def submit(self, objective):
        """Admit an objective within the configured permissions."""
        if not isinstance(objective, str) or not objective.strip():
            raise ValueError("A nonempty objective is required")
        seen = set()
        for item in self.bindings:
            if (
                not item.name
                or not all(item.drivers)
                or len(set(item.drivers)) != len(item.drivers)
                or item.name in seen
                or not set(item.after) <= seen
                or item.permission.tenant != self.tenant
            ):
                raise ValueError("Invalid task binding or dependency order")
            seen.add(item.name)
        permissions = tuple(dict.fromkeys(b.permission for b in self.bindings))
        task = self.manager.start(
            self.subject,
            self.tenant,
            permissions,
            int(time.time()) + self.lifetime,
        )
        self._runs[task.task_id] = _Run(objective)
        return task.task_id

    def _read(self, task_id):
        if task_id not in self._runs:
            raise PermissionError("Unknown task binding")
        run = self._runs[task_id]
        task = self.store.load(task_id)
        if task.subject != self.subject or task.tenant != self.tenant:
            raise PermissionError("Task identity changed")
        executions = {
            name: self.controller.get(key) for name, key in run.ids.items()
        }
        for item in self.bindings:
            if item.permission not in task.permissions:
                raise PermissionError("Task permission missing")
            snap = executions.get(item.name)
            if snap and (
                snap.task_id != task_id
                or snap.driver not in item.drivers
                or snap.execution_id not in task.execution_ids
            ):
                raise PermissionError("Execution is outside the binding")
        return task, run, executions

    def status(self, task_id):
        """Return worker results and any pending question."""
        task, run, executions = self._read(task_id)
        states = {
            b.name: executions[b.name].status
            if b.name in executions
            else "new"
            for b in self.bindings
        }
        results = {
            k: v.result
            for k, v in executions.items()
            if v.status == "completed"
        }
        status = task.status
        if run.done:
            status = "completed"
        elif task.expires_at <= time.time():
            status = "expired"
        elif task.status == "active":
            if run.pending:
                status = "waiting"
            elif "failed" in states.values():
                status = "failed"
            elif "stopped" in states.values():
                status = "stopped"
            elif "waiting" in states.values():
                status = "waiting"
        return Progress(
            task_id, status, states, results, run.pending, tuple(run.history)
        )

    def _control(self, task_id, action):
        task, run, _ = self._read(task_id)
        if run.done or task.status == "stopped":
            raise ValueError("Task is terminal")
        if action == "resume" and task.status != "paused":
            raise ValueError("Task is not paused")
        if action == "pause" and task.status != "active":
            raise ValueError("Task is not active")
        getattr(self.manager, action)(task_id)
        run.approved = None
        if action == "stop" or (
            run.pending and run.pending.decision.action == "approve"
        ):
            run.pending = None
        return self.status(task_id)

    def pause(self, task_id):
        return self._control(task_id, "pause")

    def resume(self, task_id):
        return self._control(task_id, "resume")

    def stop(self, task_id):
        return self._control(task_id, "stop")

    def respond(self, task_id, interaction_id, answer):
        """Record a verified response without running workers."""
        task, run, executions = self._read(task_id)
        pending = run.pending
        if (
            not pending
            or pending.interaction_id != interaction_id
            or task.status != "active"
            or task.expires_at <= time.time()
        ):
            raise ValueError("No matching active interaction")
        decision = pending.decision
        if decision.action == "clarify":
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("Expected a text answer")
            run.answers.append((decision.question, answer))
        else:
            if type(answer) is not bool:
                raise ValueError("Expected an explicit boolean")
            if not answer:
                return self.stop(task_id)
            if decision.action == "approve":
                snap = executions[decision.target]
                if (snap.execution_id, snap.revision) != (
                    pending.execution_id,
                    pending.revision,
                ):
                    raise ValueError(
                        "Execution changed since approval request"
                    )
                run.approved = pending
            else:
                run.answers.append((decision.question, "confirmed"))
        run.pending = None
        return self.status(task_id)

    def _on_start(self, task_id, target, driver):
        """Allow supervisors to activate the selected assignment."""

    def _choices(self, progress):
        choices = []
        for item in self.bindings:
            state = progress.states[item.name]
            if state == "new" and all(
                name in progress.results for name in item.after
            ):
                if item.alternatives:
                    choices.extend(
                        Decision("start", item.name, driver=driver)
                        for driver in item.drivers
                    )
                else:
                    choices.append(Decision("start", item.name))
            if state == "ready":
                choices.extend(
                    [
                        Decision("advance", item.name),
                        Decision("pause", item.name),
                    ]
                )
            if state == "paused":
                choices.append(Decision("resume", item.name))
            if state in ("ready", "paused", "waiting"):
                choices.append(Decision("stop", item.name))
        if len(progress.results) == len(self.bindings):
            choices.append(Decision("complete"))
        choices.extend(
            Decision(a)
            for a in ("pause", "stop", "wait", "clarify", "confirm")
        )
        return tuple(choices)

    def _validate(self, decision, choices):
        if not isinstance(decision, Decision):
            raise ValueError("Expected a structured decision")
        if decision.action in ("clarify", "confirm"):
            if (
                decision.target
                or decision.driver
                or not isinstance(decision.question, str)
                or not decision.question.strip()
            ):
                raise ValueError("Expected a question")
        elif decision not in choices:
            raise PermissionError("Decision outside offered transitions")

    async def advance(self, task_id):
        """Recheck state before applying one transition."""
        task, run, snaps = self._read(task_id)
        if run.busy:
            raise RuntimeError("Task already advancing")
        progress = self.status(task_id)
        if progress.status != "active":
            return progress
        run.busy = True
        try:
            choices = self._choices(progress)
            observation = DecisionObservation(
                task_id,
                run.objective,
                tuple(progress.states.items()),
                choices,
                tuple(run.answers),
                tuple(s.instructions for s in self.skills),
                tuple(
                    (k, json.dumps(v, sort_keys=True))
                    for k, v in progress.results.items()
                ),
            )
            approval = run.approved
            if approval:
                decision = Decision("advance", approval.decision.target)
            else:
                decision = await self.provider.decide(observation)
                if decision is None:
                    decision = Decision("wait")
            current, _, latest = self._read(task_id)
            if (
                current.revision != task.revision
                or current.status != "active"
                or current.expires_at <= time.time()
                or any(
                    latest[k].revision != v.revision for k, v in snaps.items()
                )
            ):
                return self.status(task_id)
            self._validate(decision, choices)
            question = decision.action in ("clarify", "confirm")
            if not approval:
                run.history.append(decision)
            target = decision.target
            if question:
                run.pending = PendingInteraction(uuid4().hex, decision)
            elif decision.action == "complete":
                run.done = True
            elif decision.action == "wait":
                pass
            elif not target:
                return getattr(self, decision.action)(task_id)
            elif decision.action == "start":
                binding = next(b for b in self.bindings if b.name == target)
                state = {
                    "prompt": run.objective,
                    "answers": list(run.answers),
                    "inputs": {k: progress.results[k] for k in binding.after},
                    "binding": target,
                }
                run.ids[target] = self.controller.start(
                    task_id, decision.driver or binding.driver, state
                ).execution_id
                self._on_start(
                    task_id, target, decision.driver or binding.driver
                )
            elif decision.action == "advance":
                binding = next(b for b in self.bindings if b.name == target)
                snap = latest[target]
                if binding.approval and not approval:
                    request = Decision(
                        "approve",
                        target,
                        f"Allow {snap.driver} to advance {target} "
                        f"for {binding.permission.target} "
                        f"at revision {snap.revision}?",
                    )
                    run.history.append(request)
                    run.pending = PendingInteraction(
                        uuid4().hex, request, snap.execution_id, snap.revision
                    )
                else:
                    run.approved = None
                    if approval and (snap.execution_id, snap.revision) != (
                        approval.execution_id,
                        approval.revision,
                    ):
                        raise ValueError("Stale approval")
                    await self.controller.advance(snap.execution_id)
            else:
                getattr(self.controller, decision.action)(run.ids[target])
            return self.status(task_id)
        finally:
            run.busy = False

    async def run(self, task_id, *, max_steps=32):
        """Run until blocked, finished or out of steps."""
        if max_steps < 1:
            raise ValueError("Expected positive step budget")
        for _ in range(max_steps):
            progress = await self.advance(task_id)
            if progress.status != "active" or (
                progress.history and progress.history[-1].action == "wait"
            ):
                break
        return progress
