import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_benchmark_evolution import EvolutionBenchmark


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_benchmark_evolution")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.benchmarks", name="EvolutionBenchmark"
    )
    assert entry.load() is EvolutionBenchmark


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "1.0"), ("usage", "2")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_experimentrecords_default import ExperimentPlan

    plan = ExperimentPlan(
        ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
    )
    from swarmauri_experiment_paired import PairedExperiment
    from swarmauri_benchmarkrecords_default import BenchmarkPlan

    report = EvolutionBenchmark().run(
        BenchmarkPlan(PairedExperiment(), (plan,))
    )
    assert report.passed == report.total == 2
