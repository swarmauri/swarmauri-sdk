"""An agent may already have taken action when it raises."""

from unittest.mock import Mock

import pytest

from swarmauri_workflow_statedriven.graph import WorkflowGraph
from swarmauri_workflow_statedriven.node import Node

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("data", [{"amount": 12}, ["first", "second"]])
def test_agent_failure_does_not_repeat_a_dispatch(data: object) -> None:
    agent = Mock(spec=["exec"])
    failure = RuntimeError("acknowledgement lost")
    agent.exec.side_effect = [failure, "duplicate"]
    with pytest.raises(RuntimeError) as raised:
        Node("submit", agent=agent).execute(data)
    assert raised.value is failure
    agent.exec.assert_called_once()


def test_unserializable_payload_is_passed_through_once() -> None:
    data = {"handle": object()}
    agent = Mock(spec=["exec"])
    agent.exec.return_value = "ok"
    assert Node("submit", agent=agent).execute(data) == "ok"
    agent.exec.assert_called_once_with(data)
    assert agent.exec.call_args.args[0] is data


def test_batch_stops_at_the_failed_item_without_replaying_it() -> None:
    agent = Mock(spec=["exec"])
    failure = ValueError("rejected")
    agent.exec.side_effect = ["ok", failure, "duplicate", "later"]
    with pytest.raises(ValueError, match="rejected"):
        Node("submit", agent=agent).batch([{"n": 1}, {"n": 2}, {"n": 3}])
    assert [call.args[0] for call in agent.exec.call_args_list] == [
        '{"n": 1}',
        '{"n": 2}',
    ]


def test_success_returns_the_original_result_once() -> None:
    agent = Mock(spec=["exec"])
    result = {"receipt": 42}
    agent.exec.return_value = result

    actual = Node("submit", agent=agent).execute({"amount": 12})

    assert actual is result
    agent.exec.assert_called_once_with('{"amount": 12}')


def test_result_formatting_failure_does_not_replay_agent() -> None:
    failure = RuntimeError("cannot format receipt")

    class Receipt:
        def __str__(self) -> str:
            raise failure

        def __repr__(self) -> str:
            raise failure

    receipt = Receipt()
    agent = Mock(spec=["exec"])
    agent.exec.side_effect = [receipt, "duplicate"]

    actual = Node("submit", agent=agent).execute({"amount": 12})

    assert actual is receipt
    agent.exec.assert_called_once_with('{"amount": 12}')


def test_graph_propagates_original_failure_after_one_write() -> None:
    writes: list[str] = []
    failure = TimeoutError("acknowledgement lost")

    class Writer:
        def exec(self, payload: str) -> None:
            writes.append(payload)
            raise failure

    graph = WorkflowGraph()
    graph.add_state("submit", agent=Writer())

    with pytest.raises(TimeoutError) as raised:
        graph.execute(start="submit", initial_input={"amount": 12})

    assert raised.value is failure
    assert writes == ['{"amount": 12}']
