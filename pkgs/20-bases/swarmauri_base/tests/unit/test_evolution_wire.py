import pytest
from swarmauri_base.evolution.session import State, Work, Answer
from swarmauri_base.evolution.wire import pack, unpack
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.programs.variation import Candidate
from swarmauri_values.evolution.fitness import Fitness as PortableFitness
from swarmauri_base.evaluator_pools.EvaluatorPoolBase import EvaluatorPoolBase
from swarmauri_core.evaluator_pools.IStructuredPool import IStructuredPool


@pytest.mark.unit
def test_evolution_wire():
    assert Fitness is PortableFitness
    work = Work("trial", 1, Candidate("p", ("A",)), "model", "task", 0, 7)
    score = Fitness((Objective("quality", "points"),), (1.0,))
    answer = Answer(work, score)
    state = State("trial", (work,), replies=(answer,))
    for record in (work, answer, state):
        msg = pack(record)
        assert unpack(msg) == record
        for override in (dict(identity="wrong"), dict(version=2)):
            with pytest.raises(ValueError):
                unpack({**msg, **override})
    assert not State.restore(state.checkpoint()).ask()


@pytest.mark.unit
def test_batch_keys():
    pool = EvaluatorPoolBase()
    assert isinstance(pool, IStructuredPool)
    with pytest.raises(ValueError):
        pool.evaluate_batch({}, {})
