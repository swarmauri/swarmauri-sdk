from swarmauri_benchmark_pythonbindings import PythonBindingsBenchmark
from swarmauri_experimentrecords_default import ExperimentPlan
from swarmauri_benchmarkrecords_default import BenchmarkPlan
from swarmauri_experiment_paired import PairedExperiment

task = ExperimentPlan(("old", "new"), lambda c: {"test": c == "new"})
report = PythonBindingsBenchmark().run(
    BenchmarkPlan(PairedExperiment(), (task,))
)
print(report.results[0].selected)
