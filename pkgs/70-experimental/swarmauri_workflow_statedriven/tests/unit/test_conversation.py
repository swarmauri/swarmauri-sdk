"""Workflow history records accepted outputs without changing their values."""

from unittest.mock import Mock

import pytest
from swarmauri_standard.messages.AgentMessage import AgentMessage

from swarmauri_workflow_statedriven.base import WorkflowBase
from swarmauri_workflow_statedriven.conditions.function_condition import (
    FunctionCondition,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("parallel", [False, True])
def test_capture_named_outputs_in_commit_order(parallel: bool) -> None:
    workflow = WorkflowBase()
    agent = Mock(spec=["exec", "name"])
    agent.name = "planner"
    reply = AgentMessage(content="ready", name="original")
    agent.exec.return_value = reply
    tool = Mock(spec=["call", "name"])
    tool.name = "lookup"
    tool.call.return_value = {"available": False}
    workflow.add_state("plan", agent=agent)
    workflow.add_state("check", tool=tool)
    workflow.add_transition("plan", "check", FunctionCondition(lambda _: True))

    run = workflow.run_parallel if parallel else workflow.run
    results = run("plan", "start")
    assert results["plan"] is reply
    assert results["check"] == {"available": False}
    assert reply.name == "original"
    first, second = workflow.conversation.history
    assert (first.name, first.content) == ("planner", "ready")
    assert (second.name, second.role) == ("lookup", "tool")
    assert second.content == '{"available": false}'
    reply.content = "changed"
    assert first.content == "ready"


@pytest.mark.parametrize("parallel", [False, True])
def test_repeated_outputs_and_skipped_steps(parallel: bool) -> None:
    workflow = WorkflowBase()
    agent = Mock(spec=["exec"])
    agent.exec.side_effect = ["first", None, "", RuntimeError("failed")]
    workflow.add_state("writer", agent=agent)
    run = workflow.run_parallel if parallel else workflow.run
    for _ in range(3):
        run("writer", "start")
    with pytest.raises(RuntimeError, match="failed"):
        run("writer", "start")
    assert [(m.name, m.content) for m in workflow.conversation.history] == [
        ("writer", "first"),
        ("writer", ""),
    ]
    assert not WorkflowBase().conversation.history
    workflow.conversation.clear_history()
    assert not workflow.conversation.history


def test_parallel_branches_are_recorded_once_in_result_order() -> None:
    from threading import Barrier

    workflow = WorkflowBase()
    start = Mock(spec=["exec"])
    start.exec.return_value = "start"
    workflow.add_state("start", agent=start)
    rendezvous = Barrier(2, timeout=5)

    def respond(name: str) -> str:
        rendezvous.wait()
        return name

    for name in ("left", "right"):
        agent = Mock(spec=["exec"])
        agent.exec.side_effect = lambda _, name=name: respond(name)
        workflow.add_state(name, agent=agent)
        workflow.add_transition("start", name, FunctionCondition(lambda _: True))
    results = workflow.run_parallel("start", "run", max_workers=2)
    assert sorted(results) == ["left", "right", "start"]
    assert [(m.name, m.content) for m in workflow.conversation.history] == list(
        results.items()
    )
