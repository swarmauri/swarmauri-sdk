from swarmauri_experiment_convergence import ConvergenceExperiment
from swarmauri_experimentrecords_default import ExperimentPlan

plan = ExperimentPlan(
    ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
)
experiment = ConvergenceExperiment()
print(sum(experiment.run(plan).observations["A"].values()))
