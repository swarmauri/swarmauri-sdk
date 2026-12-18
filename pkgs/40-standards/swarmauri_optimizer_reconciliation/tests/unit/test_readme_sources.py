import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_optimizer_reconciliation import ReconciliationOptimizer


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_optimizer_reconciliation")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.optimizers", name="ReconciliationOptimizer"
    )
    assert entry.load() is ReconciliationOptimizer


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "A"), ("usage", "['x']")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert ReconciliationOptimizer().optimize(
        {"a": {"x": True}}, target={"x": False}, verified={}
    )["unresolved"] == {"x"}
