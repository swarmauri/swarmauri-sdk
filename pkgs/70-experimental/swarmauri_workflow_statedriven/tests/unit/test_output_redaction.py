"""Keep workflow payloads out of console output and logs."""

from __future__ import annotations

import logging
from typing import Any

import pytest

from swarmauri_workflow_statedriven.base import WorkflowBase
from swarmauri_workflow_statedriven.conditions.function_condition import (
    FunctionCondition,
)
from swarmauri_workflow_statedriven.graph import WorkflowGraph
from swarmauri_workflow_statedriven.node import Node

pytestmark = pytest.mark.unit


class _UnformattableResult:
    """Fail if a diagnostic formats this result."""

    def __init__(self, label: str) -> None:
        self.label = label

    def __str__(self) -> str:
        raise AssertionError("__str__ must not be called")

    def __repr__(self) -> str:
        raise AssertionError("__repr__ must not be called")


def _assert_no_markers(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
    markers: tuple[str, ...],
) -> None:
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""
    for record in caplog.records:
        if record.name.startswith("swarmauri_workflow_statedriven"):
            assert all(type(arg) is int for arg in record.args)
            assert record.exc_info is None
    for marker in markers:
        assert marker not in caplog.text
        for record in caplog.records:
            assert marker not in str(record.msg)
            assert marker not in record.getMessage()
            if record.args:
                assert marker not in repr(record.args)


def test_workflow_run_and_graph_keep_inputs_and_results_out_of_output_and_logs(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    secret_input = "SYNTH_GRAPH_INPUT_MARKER_91"
    prior_result = "SYNTH_PRIOR_RESULT_MARKER_92"
    final_result = "SYNTH_FINAL_RESULT_MARKER_93"

    class FirstAgent:
        def exec(self, data: Any) -> str:
            assert data == secret_input
            return prior_result

    class SecondTool:
        def call(self, data: Any) -> str:
            assert data == prior_result
            return final_result

    wf = WorkflowBase()
    wf.add_state("first", agent=FirstAgent())
    wf.add_state("second", tool=SecondTool())
    wf.add_transition("first", "second", FunctionCondition(lambda _: True))

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        results = wf.run("first", secret_input)

    assert results == {"first": prior_result, "second": final_result}
    _assert_no_markers(
        capsys,
        caplog,
        (secret_input, prior_result, final_result, "first", "second"),
    )
    messages = [record.getMessage() for record in caplog.records]
    assert "workflow.node.start queue_size=0 completed_count=0" in messages
    assert "workflow.node.start queue_size=0 completed_count=1" in messages

    caplog.clear()
    graph = WorkflowGraph()
    graph.add_state("first", agent=FirstAgent())
    graph.add_state("second", tool=SecondTool())
    graph.add_transition("first", "second", FunctionCondition(lambda _: True))

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        graph_results = graph.execute("first", secret_input)

    assert graph_results == {"first": prior_result, "second": final_result}
    _assert_no_markers(
        capsys,
        caplog,
        (secret_input, prior_result, final_result, "first", "second"),
    )


def test_node_execute_agent_and_tool_keep_payloads_out_of_output_and_logs(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    agent_in = "SYNTH_AGENT_IN_11"
    agent_out = "SYNTH_AGENT_OUT_12"
    tool_in = "SYNTH_TOOL_IN_13"
    tool_out = "SYNTH_TOOL_OUT_14"

    class StubAgent:
        def exec(self, data: Any) -> str:
            return f"{agent_out}:{data}"

    class StubTool:
        def call(self, data: Any) -> str:
            return f"{tool_out}:{data}"

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        res_agent = Node("agent_node", agent=StubAgent()).execute(agent_in)
        res_tool = Node("tool_node", tool=StubTool()).execute(tool_in)

    assert res_agent == f"{agent_out}:{agent_in}"
    assert res_tool == f"{tool_out}:{tool_in}"
    _assert_no_markers(
        capsys,
        caplog,
        (agent_in, agent_out, tool_in, tool_out, "agent_node", "tool_node"),
    )
    messages = [record.getMessage() for record in caplog.records]
    assert "node.execute.complete backend=agent" in messages
    assert "node.execute.complete backend=tool" in messages


def test_node_batch_native_and_per_item_keep_payloads_out_of_output_and_logs(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    markers = (
        "SYNTH_BATCH_AGENT_IN_21",
        "SYNTH_BATCH_AGENT_OUT_22",
        "SYNTH_BATCH_TOOL_IN_23",
        "SYNTH_BATCH_TOOL_OUT_24",
        "SYNTH_ITEM_AGENT_IN_25",
        "SYNTH_ITEM_AGENT_OUT_26",
        "SYNTH_ITEM_TOOL_IN_27",
        "SYNTH_ITEM_TOOL_OUT_28",
    )

    class NativeBatchAgent:
        def exec(self, data: Any) -> str:
            raise AssertionError("native batch should not fall back to exec")

        def batch(self, inputs: list[Any]) -> list[str]:
            return [f"SYNTH_BATCH_AGENT_OUT_22:{item}" for item in inputs]

    class NativeBatchTool:
        def call(self, data: Any) -> str:
            raise AssertionError("native batch should not fall back to call")

        def batch(self, inputs: list[Any]) -> list[str]:
            return [f"SYNTH_BATCH_TOOL_OUT_24:{item}" for item in inputs]

    class PerItemAgent:
        def exec(self, data: Any) -> str:
            return f"SYNTH_ITEM_AGENT_OUT_26:{data}"

    class PerItemTool:
        def call(self, data: Any) -> str:
            return f"SYNTH_ITEM_TOOL_OUT_28:{data}"

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        native_a = Node("SYNTH_BATCH_NAME", agent=NativeBatchAgent()).batch(
            ["SYNTH_BATCH_AGENT_IN_21"]
        )
        native_t = Node("nt", tool=NativeBatchTool()).batch(
            ["SYNTH_BATCH_TOOL_IN_23"]
        )
        item_a = Node("ia", agent=PerItemAgent()).batch(
            ["SYNTH_ITEM_AGENT_IN_25"]
        )
        item_t = Node("it", tool=PerItemTool()).batch(
            ["SYNTH_ITEM_TOOL_IN_27"]
        )

    assert native_a == ["SYNTH_BATCH_AGENT_OUT_22:SYNTH_BATCH_AGENT_IN_21"]
    assert native_t == ["SYNTH_BATCH_TOOL_OUT_24:SYNTH_BATCH_TOOL_IN_23"]
    assert item_a == ["SYNTH_ITEM_AGENT_OUT_26:SYNTH_ITEM_AGENT_IN_25"]
    assert item_t == ["SYNTH_ITEM_TOOL_OUT_28:SYNTH_ITEM_TOOL_IN_27"]
    _assert_no_markers(capsys, caplog, markers + ("SYNTH_BATCH_NAME",))


def test_failures_propagate_single_dispatch_without_logging_exception_text(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    exc_marker = "SYNTH_EXCEPTION_SECRET_31"
    input_marker = "SYNTH_FAILED_INPUT_32"
    calls: list[Any] = []

    class FailingAgent:
        def exec(self, data: Any) -> Any:
            calls.append(data)
            raise RuntimeError(f"boom {exc_marker}")

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        with pytest.raises(RuntimeError, match=exc_marker):
            Node("fail_agent", agent=FailingAgent()).execute(input_marker)

    assert calls == [input_marker]
    _assert_no_markers(capsys, caplog, (exc_marker, input_marker))


def test_unformattable_results_pass_through_untouched_under_debug_logging(
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    res_exec = _UnformattableResult("exec")
    res_native_batch = [_UnformattableResult("native")]
    res_item_1 = _UnformattableResult("item1")
    res_item_2 = _UnformattableResult("item2")
    res_wf = _UnformattableResult("wf")

    exec_calls = 0

    class ExecAgent:
        def exec(self, data: Any) -> _UnformattableResult:
            nonlocal exec_calls
            exec_calls += 1
            return res_exec

    class NativeBatchAgent:
        def exec(self, data: Any) -> Any:
            raise AssertionError("exec must not be called")

        def batch(self, inputs: list[Any]) -> list[_UnformattableResult]:
            return res_native_batch

    class PerItemTool:
        def __init__(self) -> None:
            self.items = [res_item_1, res_item_2]
            self.calls = 0

        def call(self, data: Any) -> _UnformattableResult:
            item = self.items[self.calls]
            self.calls += 1
            return item

    class WfAgent:
        def exec(self, data: Any) -> _UnformattableResult:
            return res_wf

    with caplog.at_level(
        logging.DEBUG, logger="swarmauri_workflow_statedriven"
    ):
        assert Node("e", agent=ExecAgent()).execute("payload") is res_exec
        assert exec_calls == 1
        assert (
            Node("nb", agent=NativeBatchAgent()).batch(["a"])
            is res_native_batch
        )
        per_item_tool = PerItemTool()
        per_item_out = Node("pi", tool=per_item_tool).batch(["a", "b"])
        assert per_item_out == [res_item_1, res_item_2]
        assert per_item_out[0] is res_item_1
        assert per_item_out[1] is res_item_2

        wf = WorkflowBase()
        wf.add_state("only", agent=WfAgent())
        wf_results = wf.run("only", "initial")
        assert wf_results["only"] is res_wf

    _assert_no_markers(capsys, caplog, ("payload", "initial"))
