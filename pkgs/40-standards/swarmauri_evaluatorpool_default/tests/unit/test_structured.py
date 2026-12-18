import pytest
from swarmauri_core.evaluator_results import (
    CheckResult,
    EvaluationContext,
    Evidence,
    Expectation,
    Observation,
    SubjectRef,
)
from swarmauri_core.evaluators import IEvaluator, ICheck
from swarmauri_base.evaluators import CheckBase, CompositeEvaluatorBase
from swarmauri_base.evaluator_results.structured import (
    result_schema,
    as_program_result,
)
from swarmauri_evaluatorpool_default import EvaluatorPool


class Exists(CheckBase):
    def evaluate(self, subject, **kwargs):
        return CheckResult(
            Expectation("file", "present", "policy"),
            "pass" if subject.is_file() else "fail",
            "exists",
            Observation(
                subject.name,
                Evidence(subject.name, "v1", "filesystem", "observed"),
            ),
        )


class Pair(CompositeEvaluatorBase):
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
        as_program_result(pair, None)


@pytest.mark.unit
def test_stale_or_claimed_results_do_not_clear_or_block(tmp_path):
    from dataclasses import replace

    result = Pair().evaluate(tmp_path / "missing")
    context = replace(result.context, subject=SubjectRef("file", "pair", "v2"))
    review = Pair.aggregate(context, [result])
    assert review.coverage == 0
    assert review.verdict == "indeterminate"


@pytest.mark.unit
@pytest.mark.parametrize(
    "revision,level", [("v0", "observed"), ("v1", "claimed")]
)
def test_unconfirmed_exemption_stays_required(tmp_path, revision, level):
    from dataclasses import replace

    path = tmp_path / "example"
    path.touch()
    pair = Pair().evaluate(path)
    passed, missing = pair.children
    exemption = replace(missing, outcome="not_applicable")
    assert Pair.aggregate(pair.context, [passed, exemption]).verdict == "ready"
    evidence = replace(
        exemption.observation.evidence, revision=revision, level=level
    )
    unresolved = replace(
        exemption,
        observation=replace(exemption.observation, evidence=evidence),
    )
    review = Pair.aggregate(pair.context, [passed, unresolved])
    assert review.verdict == "indeterminate"
    assert review.coverage == 0.5
