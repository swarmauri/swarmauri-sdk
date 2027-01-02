from swarmauri_termination_convergence import ConvergenceTermination
from swarmauri_base.termination_criteria.progress import Progress

print(
    ConvergenceTermination().stop(
        Progress(20, 1000, (1, 1, 1, 1), checks=(True,))
    )
)
