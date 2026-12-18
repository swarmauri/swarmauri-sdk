import json
from pathlib import Path
import pytest
from swarmauri_benchmark_pythonbindings import replay, PythonBindingsBenchmark


@pytest.mark.unit
def test_branch_selections():
    data = json.loads(
        Path(replay.__file__).with_name("branch-replay.json").read_text()
    )
    assert len(set(data["order"])) == 150
    scores = replay.replay()
    assert scores.pop("routed")[1:] == [102, 40]
    assert scores == data["expected"]
    assert len(PythonBindingsBenchmark.checks(lambda tree: set())) == 14
