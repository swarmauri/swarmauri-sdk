from swarmauri_benchmark_pythonbindings import PythonBindingsBenchmark
from swarmauri_core.experiments.types import ExperimentPlan
from swarmauri_core.benchmarks.types import BenchmarkPlan
from swarmauri_experiment_paired import PairedExperiment

task = ExperimentPlan(("old", "new"), lambda c: {"test": c == "new"})
report = PythonBindingsBenchmark().run(
    BenchmarkPlan(PairedExperiment(), (task,))
)
print(report.results[0].selected)
