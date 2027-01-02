from swarmauri_termination_composite import CompositeTermination
from swarmauri_base.termination_criteria.progress import Progress

print(
    CompositeTermination().stop(
        Progress(20, 1000, (1, 1, 1, 1), checks=(True,))
    )
)
