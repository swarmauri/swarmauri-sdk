from swarmauri_experiment_paired import PairedExperiment
from swarmauri_experimentrecords_default import ExperimentPlan

plan = ExperimentPlan(
    ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
)
experiment = PairedExperiment()
print(sum(experiment.run(plan).observations["A"].values()))
