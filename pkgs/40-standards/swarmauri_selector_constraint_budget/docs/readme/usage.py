from swarmauri_selector_constraint_budget import ConstraintBudgetSelector
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection

row = Scored("a", Fitness((Objective("quality", "units"),), (1,)))
print(
    ConstraintBudgetSelector().select(Selection((row,), incumbent="a")).ids[0]
)
