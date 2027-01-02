from swarmauri_termination_resource_budget import ResourceBudgetTermination
from swarmauri_base.termination_criteria.progress import Progress

print(
    ResourceBudgetTermination().stop(
        Progress(20, 1000, (1, 1, 1, 1), checks=(True,))
    )
)
