import pytest
from swarmauri_analyzerpool_default import AnalyzerPool, ThreadedAnalyzerPool
from swarmauri_recombinator_instruction_crossover import (
    AlternatingCrossover,
    InstructionCrossover,
)
from swarmauri_base.programs.variation import Edit, Candidate
from swarmauri_base.fitness.population import AnalysisRequest, Scored, Study
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_analyzer_failure import FailureAnalyzer
from swarmauri_analyzer_population import PopulationAnalyzer


@pytest.mark.parametrize(
    "op,expected",
    [
        (InstructionCrossover, ("a", "B", "C")),
        (AlternatingCrossover, ("a", "B", "c")),
    ],
)
def test_recombination(op, expected):
    a, b = Candidate("a", ("a", "b", "c")), Candidate("b", ("A", "B", "C"))
    child = op().combine(Edit(a, index=1, other=b))
    assert child.parents == ("a", "b") and child.program == expected
    with pytest.raises(ValueError):
        op().combine(Edit(a, index=1, other=a))


@pytest.mark.parametrize("pool", [AnalyzerPool, ThreadedAnalyzerPool])
def test_ordered_analyses(pool):
    row = Scored("a", Fitness((Objective("x", "pt"),), (1.0,)))
    req = AnalysisRequest(
        Study((row,), survivors=("a",)),
        (("z", FailureAnalyzer()), ("a", PopulationAnalyzer())),
    )
    result = pool().analyze(req)
    assert list(result) == ["z", "a"] and result == AnalyzerPool().analyze(req)
    with pytest.raises(ValueError):
        pool().analyze(AnalysisRequest(req.study, req.checks * 2))
