# File: tests/workflows/test_graph.py

import shutil
import struct
import subprocess

import pytest
from swarmauri_workflow_statedriven.graph import WorkflowGraph
from swarmauri_workflow_statedriven.conditions.function_condition import (
    FunctionCondition,
)


class DummyAgent:
    """Simple agent stub with exec(input) -> f"{input}_out"."""

    def exec(self, input_data):
        return f"{input_data}_out"


@pytest.mark.unit
def test_execute_returns_expected_results():
    """
    File: workflows/graph.py
    Class: WorkflowGraph
    Method: execute

    Test that execute runs a simple two‑state workflow correctly.
    """
    wf = WorkflowGraph()
    a_agent = DummyAgent()
    b_agent = DummyAgent()
    wf.add_state("A", agent=a_agent)
    wf.add_state("B", agent=b_agent)

    def always_true(_state):
        return True

    wf.add_transition("A", "B", FunctionCondition(always_true))

    results = wf.execute("A", "start")
    assert results["A"] == "start_out"
    assert results["B"] == "start_out_out"


@pytest.mark.unit
def test_visualize_returns_dot_string_and_contains_nodes_edges(tmp_path):
    """
    File: workflows/graph.py
    Class: WorkflowGraph
    Method: visualize

    visualize() should return a DOT string with node and edge definitions.
    """
    wf = WorkflowGraph()
    wf.add_state("X", agent=DummyAgent())
    wf.add_state("Y", agent=DummyAgent())

    def always_true(_state):
        return True

    wf.add_transition("X", "Y", FunctionCondition(always_true))

    dot = wf.visualize()
    # Return type is str (DOT source)
    assert isinstance(dot, str)
    # Should include graph declaration
    assert dot.startswith("digraph workflow")
    # Should list both nodes
    assert '"X";' in dot
    assert '"Y";' in dot
    # Should include the edge with condition label
    assert '"X" -> "Y" [label="FunctionCondition"];' in dot

    # Now test writing to file
    basename = tmp_path / "my_workflow"
    dot2 = wf.visualize(str(basename))
    # Should still return the same content
    assert dot2 == dot
    dot_file = basename.with_suffix(".dot")
    assert dot_file.exists()
    content = dot_file.read_text(encoding="utf-8")
    assert content == dot


@pytest.mark.unit
def test_dot_quotes_names_and_conditions():
    wf = WorkflowGraph()
    name = 'A"; extra -> "B'
    condition = type('C"\\D', (FunctionCondition,), {})
    wf.add_state(name, agent=DummyAgent())
    wf.add_state("雪\nB", agent=DummyAgent())
    wf.add_transition(name, "雪\nB", condition(lambda _: True))
    assert wf.to_dot().splitlines() == [
        "digraph workflow {",
        r'  "A\"; extra -> \"B";',
        r'  "雪\nB";',
        r'  "A\"; extra -> \"B" -> "雪\nB" [label="C\"\\D"];',
        "}",
    ]


@pytest.mark.unit
def test_missing_graphviz_only_affects_png(monkeypatch, tmp_path):
    monkeypatch.setattr(shutil, "which", lambda _: None)
    wf = WorkflowGraph()
    wf.add_state("A", agent=DummyAgent())
    assert wf.visualize() == wf.to_dot()
    assert wf.execute("A", "x") == {"A": "x_out"}
    with pytest.raises(RuntimeError, match="Install Graphviz"):
        wf.visualize_png_headless(str(tmp_path / "missing.png"))
    assert not list(tmp_path.iterdir())


@pytest.mark.unit
@pytest.mark.parametrize("bad", [0, -1, 4097, True, 1.5, "800"])
def test_reject_invalid_dimensions(tmp_path, bad):
    wf = WorkflowGraph()
    for kwargs in ({"width": bad}, {"height": bad}):
        with pytest.raises(ValueError, match="dimensions"):
            wf.visualize_png_headless(str(tmp_path / "invalid.png"), **kwargs)
    assert not list(tmp_path.iterdir())


@pytest.mark.unit
@pytest.mark.parametrize(
    "failure", ["exit", "timeout", "invalid", "missing", "truncated"]
)
def test_render_failure_preserves_destination(monkeypatch, tmp_path, failure):
    path = tmp_path / "keep.png"
    path.write_bytes(b"original")
    wf = WorkflowGraph()
    wf.add_state("private", agent=DummyAgent())
    monkeypatch.setattr(shutil, "which", lambda _: "/trusted/dot")

    def fail(command, **kwargs):
        assert command[:3] == ["/trusted/dot", "-Tpng", "-Gdpi=72"]
        assert len(command) == 4
        assert not kwargs.get("shell")
        assert kwargs["input"] == wf.to_dot().encode()
        assert kwargs["stderr"] == subprocess.DEVNULL
        assert kwargs["timeout"] == 15
        assert kwargs["check"]
        if failure == "exit":
            raise subprocess.CalledProcessError(1, command, stderr=b"private")
        if failure == "timeout":
            raise subprocess.TimeoutExpired(command, 15)
        if failure == "missing":
            raise FileNotFoundError
        if failure == "truncated":
            kwargs["stdout"].write(
                b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
                + struct.pack(">II", 20, 20)
            )
            return
        kwargs["stdout"].write(b"not a png")

    monkeypatch.setattr(subprocess, "run", fail)
    with pytest.warns(DeprecationWarning), pytest.raises(RuntimeError) as err:
        wf.visualize_png_headless(str(path), 800, 600, "unused", "unused")
    assert "private" not in str(err.value)
    assert path.read_bytes() == b"original"
    assert list(tmp_path.iterdir()) == [path]


@pytest.mark.unit
@pytest.mark.skipif(
    shutil.which("dot") is None, reason="Graphviz not installed"
)
def test_native_png(tmp_path):
    wf = WorkflowGraph()
    start = 'Draft "one" \\ test'
    wf.add_state(start, agent=DummyAgent())
    wf.add_state("Review", agent=DummyAgent())
    wf.add_transition(start, "Review", FunctionCondition(lambda _: True))
    path = tmp_path / "new dir" / "graph ; example.png"
    assert wf.visualize_png_headless(str(path), 120, 80) == str(path)
    data = path.read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
    width, height = struct.unpack(">II", data[16:24])
    assert 0 < width <= 120
    assert 0 < height <= 80
    assert data.endswith(b"IEND\xaeB`\x82")
