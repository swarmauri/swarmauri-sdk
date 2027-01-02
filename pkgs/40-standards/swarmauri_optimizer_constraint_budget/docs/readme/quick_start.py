from swarmauri_optimizer_constraint_budget import ConstraintBudgetOptimizer

provider = ConstraintBudgetOptimizer()
print(provider.evaluate({"a": (1,)}, costs={"a": 3}, budget=4, floors=(1,)))
