import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evaluator_repository import RepositoryEvaluator


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evaluator_repository")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="RepositoryEvaluator"
    )
    assert entry.load() is RepositoryEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "ready"), ("usage", "blocked")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_evaluationrecords_default import (
        EvaluationContext,
        SubjectRef,
    )

    ctx = EvaluationContext(
        SubjectRef("repo", "demo", "r1"), "files", "v1", "run"
    )
    from swarmauri_evaluationrecords_default.subjects import RepositorySnapshot

    def check(files, complete=True):
        return RepositoryEvaluator().evaluate(
            RepositorySnapshot(
                ctx, frozenset({"README"}), frozenset(files), complete
            )
        )

    assert check([], False).verdict == "indeterminate"
    assert check(["README"], False).coverage == 1
