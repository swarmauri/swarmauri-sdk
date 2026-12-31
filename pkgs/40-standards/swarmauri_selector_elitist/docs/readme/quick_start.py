from swarmauri_selector_elitist import ElitistSelector
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection

row = Scored("a", Fitness((Objective("quality", "units"),), (1,)))
print(ElitistSelector().select(Selection((row,), incumbent="a")).ids[0])
