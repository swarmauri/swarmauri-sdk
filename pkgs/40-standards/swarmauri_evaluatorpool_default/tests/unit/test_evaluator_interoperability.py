import asyncio
import pytest
from swarmauri_program_default import Program
from swarmauri_evaluatorpool_default import EvaluatorPool
from swarmauri_evaluator_abstractmethods import AbstractMethodsEvaluator
from swarmauri_core.evaluators.IEvaluate import IEvaluate
from swarmauri_base.evaluator_results.EvalResultBase import EvalResultBase


@pytest.fixture
def pool():
    pool = EvaluatorPool()
    pool.initialize()
    yield pool
    pool.shutdown()


@pytest.mark.unit
def test_real_evaluator_parity(pool):
    program = Program(
        content={
            "a.py": "from abc import ABC, abstractmethod\n"
            "class A(ABC):\n    @abstractmethod\n    def x(self): ..."
        }
    )
    evaluator = AbstractMethodsEvaluator()
    pool.add_evaluator(evaluator, "abstract")
    assert evaluator.evaluate(program=program)[0] == 1
    assert pool.evaluate([program])[0].score == 1
    assert asyncio.run(pool.evaluate_async([program]))[0].score == 1


class Fixed(IEvaluate):
    def __init__(self, value):
        self.value = value

    def evaluate(self, program, **kwargs):
        if isinstance(self.value, Exception):
            raise self.value
        return self.value

    def reset(self):
        pass


@pytest.mark.unit
def test_order_and_single_aggregation(pool):
    p = Program()
    assert pool.evaluate([p])[0].score == 0
    for name, value in [
        ("zero", (0, {})),
        ("mapping", {"score": 2}),
        ("object", EvalResultBase(3, {}, p)),
    ]:
        pool.add_evaluator(Fixed(value), name)
    with pytest.raises(ValueError):
        pool.add_evaluator(Fixed(5), "zero")
    calls = []
    pool.set_aggregation_function(lambda xs: calls.append(xs) or xs[-1])
    calls.clear()
    res = pool.evaluate([p])[0]
    assert calls == [[0, 2, 3]]
    assert res.score == 3 and not res.metadata["incomplete"]


@pytest.mark.unit
@pytest.mark.parametrize(
    "bad", [{}, (float("nan"), {}), (1, 2), RuntimeError("boom"), (True, {})]
)
def test_error_is_explicit(pool, bad):
    pool.add_evaluator(Fixed(bad), "invalid")
    result = pool.evaluate([Program()])[0]
    assert result.metadata["incomplete"]
    assert result.metadata["evaluator_metadata"]["invalid"]["error"]
