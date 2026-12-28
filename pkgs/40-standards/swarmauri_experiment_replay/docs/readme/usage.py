from swarmauri_experiment_replay import ReplayExperiment
from swarmauri_experimentrecords_default import ExperimentPlan

plan = ExperimentPlan(
    ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
)
experiment = ReplayExperiment(
    records={
        "A": {"api": True, "test": False},
        "B": {"api": True, "test": True},
    }
)
print(sum(experiment.run(plan).observations["A"].values()))
