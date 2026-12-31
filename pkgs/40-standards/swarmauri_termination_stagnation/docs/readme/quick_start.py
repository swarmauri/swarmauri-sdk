from swarmauri_termination_stagnation import StagnationTermination
from swarmauri_base.termination_criteria.progress import Progress

print(
    StagnationTermination().stop(
        Progress(20, 1000, (1, 1, 1, 1), checks=(True,))
    )
)
