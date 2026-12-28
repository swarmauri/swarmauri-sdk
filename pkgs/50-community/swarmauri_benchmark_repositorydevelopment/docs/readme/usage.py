from swarmauri_benchmark_repositorydevelopment import (
    RepositoryDevelopmentBenchmark,
)
from swarmauri_base.experiments import ExperimentPlan
from swarmauri_benchmarkrecords_default import BenchmarkPlan
from swarmauri_experiment_paired import PairedExperiment

task = ExperimentPlan(("old", "new"), lambda c: {"test": c == "new"})
report = RepositoryDevelopmentBenchmark().run(
    BenchmarkPlan(PairedExperiment(), (task,))
)
print(report.results[0].selected)
