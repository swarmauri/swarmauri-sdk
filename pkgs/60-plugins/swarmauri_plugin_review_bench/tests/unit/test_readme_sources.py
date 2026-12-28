import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_plugin_review_bench import ReviewBenchPlugin


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_plugin_review_bench")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.plugins", name="ReviewBenchPlugin"
    )
    assert entry.load() is ReviewBenchPlugin


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "40"), ("usage", "102")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as root:
        path = Path(root) / "ledger.db"
        task = {
            "goal": "check x",
            "roles": ["candidate_a", "candidate_b", "reconcile"],
            "actions": [
                {"category": "api", "item": "x", "severity": "verify"}
            ],
        }
        result = ReviewBenchPlugin().simulate(task, path)
        assert (
            result["actual_tokens"] == 0
            and len(result["synthetic_sessions"]) == 3
        )
        with pytest.raises(ValueError):
            ReviewBenchPlugin().simulate(task, path)
        with pytest.raises(ValueError):
            ReviewBenchPlugin().simulate(dict(task, roles=["x"] * 4), path)
