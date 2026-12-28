import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_benchmark_repositorydevelopment import (
    RepositoryDevelopmentBenchmark,
)


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_benchmark_repositorydevelopment")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.benchmarks", name="RepositoryDevelopmentBenchmark"
    )
    assert entry.load() is RepositoryDevelopmentBenchmark


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "1.0"), ("usage", "new")]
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
    from swarmauri_benchmarkrecords_default import BenchmarkPlan
    from swarmauri_experiment_paired import PairedExperiment

    task = ExperimentPlan(("old", "new"), lambda c: {"test": c == "new"})
    report = RepositoryDevelopmentBenchmark().run(
        BenchmarkPlan(PairedExperiment(), (task,))
    )
    assert report.total == 1
