from swarmauri_experiment_holdout import HoldoutExperiment
from swarmauri_base.experiments import ExperimentPlan


def evaluate(key):
    return {"api": True, "test": key == "b"}


plan = ExperimentPlan(
    ("a", "b"), evaluate, holdout=lambda key: {"hidden": False}
)
result = HoldoutExperiment().run(plan)
print(result.validation["hidden"])
