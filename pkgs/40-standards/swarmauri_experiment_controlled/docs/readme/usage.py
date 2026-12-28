from swarmauri_experiment_controlled import ControlledExperiment
from swarmauri_experimentrecords_default import ExperimentPlan


def evaluate(key):
    return {"api": True, "test": key == "b"}


plan = ExperimentPlan(
    ("a", "b"),
    evaluate,
    conditions=lambda key: {"runtime": "3.13", "suite": "v1"},
)
result = ControlledExperiment().run(plan)
print(result.observations["a"]["test"])
