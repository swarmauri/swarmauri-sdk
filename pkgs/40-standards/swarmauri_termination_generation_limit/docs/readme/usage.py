from swarmauri_termination_generation_limit import GenerationLimitTermination
from swarmauri_base.termination_criteria.progress import Progress

print(
    GenerationLimitTermination().stop(
        Progress(20, 1000, (1, 1, 1, 1), checks=(True,))
    )
)
