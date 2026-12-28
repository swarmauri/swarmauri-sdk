from swarmauri_benchmark_evolution import EvolutionBenchmark
from swarmauri_core.experiments.types import ExperimentPlan
from swarmauri_experiment_paired import PairedExperiment
from swarmauri_core.benchmarks.types import BenchmarkPlan

plan = ExperimentPlan(
    ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
)

report = EvolutionBenchmark().run(BenchmarkPlan(PairedExperiment(), (plan,)))
print(report.score)
