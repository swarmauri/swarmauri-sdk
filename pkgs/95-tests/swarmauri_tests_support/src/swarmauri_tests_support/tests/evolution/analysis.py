from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored, Study


from swarmauri_analyzer_mutation_effectiveness import (
    MutationEffectivenessAnalyzer,
)
from swarmauri_analyzer_pareto import ParetoAnalyzer
from swarmauri_measurement_beneficial_mutation_rate import (
    BeneficialMutationRateMeasurement,
)
from swarmauri_measurement_generations_to_convergence import (
    GenerationsToConvergenceMeasurement,
)
from swarmauri_measurement_cost_adjusted_improvement import (
    CostAdjustedImprovementMeasurement,
)
from swarmauri_analyzer_interference import InterferenceAnalyzer
from swarmauri_analyzer_interaction import InteractionAnalyzer
import pytest


def row(k, v):
    return Scored(
        k,
        Fitness((Objective("score", "points"),), (v,)),
        cost=1,
        parents=() if k == "a" else ("a",),
    )


study = Study(
    (row("a", 1), row("b", 2)),
    ("b",),
    (1, 2),
    (0,),
    (
        (frozenset(), 0),
        (frozenset("a"), 0),
        (frozenset("b"), 0),
        (frozenset("ab"), 1),
    ),
    ("a", "b"),
    ((True, False),),
    2,
)


def test_analyze():
    assert ParetoAnalyzer().analyze(study).members == ("b",)
    assert MutationEffectivenessAnalyzer().analyze(study).measures == (
        ("seed.beneficial", 1),
    )
    assert BeneficialMutationRateMeasurement().calculate(study) == 1
    assert GenerationsToConvergenceMeasurement().calculate(study) == 1
    assert CostAdjustedImprovementMeasurement().calculate(study) == 1
    assert InterferenceAnalyzer().analyze(study).measures == (("loss", 1),)
    assert InteractionAnalyzer().analyze(study).measures == (("contrast", 1),)
    with pytest.raises(ValueError):
        MutationEffectivenessAnalyzer().analyze(Study((row("b", 1),)))
    assert (
        BeneficialMutationRateMeasurement().calculate(Study((row("a", 1),)))
        is None
    )
