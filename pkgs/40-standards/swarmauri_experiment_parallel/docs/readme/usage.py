from swarmauri_experiment_parallel import ParallelExperiment
from swarmauri_experimentrecords_default import ExperimentPlan

plan = ExperimentPlan(
    ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
)
experiment = ParallelExperiment()
print(sum(experiment.run(plan).observations["A"].values()))
