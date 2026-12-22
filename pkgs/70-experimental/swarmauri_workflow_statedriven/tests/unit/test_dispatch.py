"""An agent may already have taken action when it raises."""

from unittest.mock import Mock

import pytest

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
    agent.exec.side_effect = ["ok", ValueError("rejected"), "duplicate", "later"]
    with pytest.raises(ValueError, match="rejected"):
        Node("submit", agent=agent).batch([{"n": 1}, {"n": 2}, {"n": 3}])
    assert [call.args[0] for call in agent.exec.call_args_list] == [
        '{"n": 1}',
        '{"n": 2}',
    ]
