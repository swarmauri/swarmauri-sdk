from swarmauri_evaluatorresult_evalresult import EvalResult
import pytest
import swarmauri_evaluationrecords_default as default_records
from swarmauri_evaluationrecords_default import (
    result_schema,
    CheckResult,
    EvaluationContext,
    Evidence,
    Expectation,
    EvaluationObservation,
    SubjectRef,
)
from swarmauri_core.evaluators import IEvaluator, ICheck
from swarmauri_base.evaluators import CheckBase, CompositeEvaluatorBase
from swarmauri_base.evaluator_results.structured import (
    as_program_result,
)
from swarmauri_evaluatorpool_default import EvaluatorPool


class Exists(CheckBase):
    def evaluate(self, subject, **kwargs):
        return CheckResult(
            Expectation("file", "present", "policy"),
            "pass" if subject.is_file() else "fail",
            "exists",
            EvaluationObservation(
                subject.name,
                Evidence(subject.name, "v1", "filesystem", "observed"),
            ),
        )


class Pair(CompositeEvaluatorBase):
    records = default_records

    def evaluate(self, subject, **kwargs):
        context = EvaluationContext(
            SubjectRef("file", "pair", "v1"), "files", "1", "r"
        )
        return self.aggregate(
            context,
            [
                Exists().evaluate(subject),
                Exists().evaluate(subject.parent / "absent"),
            ],
        )


@pytest.mark.unit
def test_structured_dispatch(tmp_path):
    path = tmp_path / "example"
    path.touch()
    assert isinstance(Exists(), (ICheck, IEvaluator))
    pool = EvaluatorPool()
    pool.initialize()
    try:
        results = pool.evaluate_structured(
            path, {"one": Exists(), "pair": Pair()}
        )
    finally:
        pool.shutdown()
    assert results["one"] == Exists().evaluate(path)
    pair = results["pair"]
    assert pair == Pair().evaluate(path)
    assert pair.verdict == "blocked"
    nested = Pair.aggregate(pair.context, [pair])
    assert nested.verdict == "blocked"
    assert (
        result_schema.validate_json(result_schema.dump_json(nested)) == nested
    )
    with pytest.raises(ValueError):
        as_program_result(pair, None, result_factory=EvalResult)


@pytest.mark.unit
def test_stale_or_claimed_results_do_not_clear_or_block(tmp_path):

    result = Pair().evaluate(tmp_path / "missing")
    context = result.context.revised(subject=SubjectRef("file", "pair", "v2"))
    review = Pair.aggregate(context, [result])
    assert review.coverage == 0
    assert review.verdict == "indeterminate"
