from swarmauri_selector_pareto_improvement import ParetoImprovementSelector
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection

row = Scored("a", Fitness((Objective("quality", "units"),), (1,)))
print(
    ParetoImprovementSelector().select(Selection((row,), incumbent="a")).ids[0]
)
