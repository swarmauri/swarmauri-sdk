from swarmauri_analyzerpool_default import AnalyzerPool
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored, Study


from swarmauri_base.fitness.population import AnalysisRequest
from swarmauri_analyzer_population import PopulationAnalyzer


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

print(
    len(
        AnalyzerPool().analyze(
            AnalysisRequest(study, (("p", PopulationAnalyzer()),))
        )
    )
)
