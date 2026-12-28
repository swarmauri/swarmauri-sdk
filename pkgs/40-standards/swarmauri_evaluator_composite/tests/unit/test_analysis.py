"""End-to-end exercises on real structured pool dispatch."""

from dataclasses import replace
from math import log, sqrt

import pytest
from swarmauri_core.evaluator_results import (
    SubjectRef,
    EvaluationContext,
    Expectation,
    Evidence,
)
from swarmauri_evaluatorpool_default import EvaluatorPool
from swarmauri_evaluator_composite import (
    CompositeEvaluator,
    Assessment,
    Criterion,
    Profile,
    Archive,
    Trajectory,
)


def subject(rev, facts, *, level="verified", name="client"):
    ctx = EvaluationContext(
        SubjectRef("package", name, rev), "api", "release", "run"
    )
    return Assessment(
        ctx,
        tuple(
            Criterion(
                d,
                Expectation(k, "Implement " + k, "spec"),
                Evidence(k + ".log", rev, "test", level),
                v,
            )
            for d, k, v in facts
        ),
    )


def profile(rev, states, **kwargs):
    data = subject(
        rev,
        [
            ("missingness", key, None if flag is None else (flag,))
            for key, flag in zip("abcd", states, strict=True)
        ],
        **kwargs,
    )
    return Profile.from_result(CompositeEvaluator().evaluate(data))


@pytest.mark.unit
def test_all_dimensions():
    facts = {
        "missingness": (True,),
        "correctness": (1, 2),
        "coverage": (True,),
        "consistency": ("ok", "ok"),
        "drift": ("v1", "v1"),
        "redundancy": (False, False),
        "verifiability": (True, True),
        "conformance": (True,),
        "freshness": (10, 10),
    }
    data = subject("v1", [(d, "query", v) for d, v in facts.items()])
    pool = EvaluatorPool()
    pool.initialize()
    try:
        engine = CompositeEvaluator(weights=dict.fromkeys(facts, 1))
        r = engine.evaluate(data, pool=pool)
        assert engine.evaluate(data, pool=pool) == r
    finally:
        pool.shutdown()
    assert r.score == pytest.approx(8 / 9)
    assert r.verdict == "blocked"
    assert r.counts == {"pass": 8, "fail": 1}
    assert set(r.measurements) == set(facts)
    assert r.measurements["drift"] == 0
    assert Profile(r).vector()["drift"] == 1


@pytest.mark.unit
def test_noncompensatory_gates_and_unknowns():
    data = subject(
        "1", [("coverage", "a", (True,)), ("coverage", "b", (False,))]
    )
    a, b = data.criteria
    b = replace(b, expectation=replace(b.expectation, required=False))
    data = replace(data, criteria=(a, b))
    engine = CompositeEvaluator(
        thresholds={"coverage": 0.8}, weights={"coverage": 1}
    )
    assert CompositeEvaluator().evaluate(data).verdict == "ready"
    assert engine.evaluate(data).verdict == "blocked"
    data = replace(data, criteria=(a, replace(b, values=None)))
    result = engine.evaluate(data)
    assert result.verdict == "indeterminate"
    assert result.score is None
    assert Profile(result).vector()["coverage"] is None
    assert (
        engine.evaluate(
            replace(data, criteria=(a, replace(b, applicable=False)))
        ).verdict
        == "ready"
    )
    with pytest.raises(ValueError):
        replace(data, criteria=(a, a))
    with pytest.raises(ValueError):
        CompositeEvaluator(weights={"drift": 1}).evaluate(data)


@pytest.mark.unit
def test_equal_rate_and_change():
    a = profile("v1", [True, True, False, False])
    b = profile("v2", [True, False, True, False])
    assert a.vector() == b.vector() == {"missingness": 0.5}
    t = Trajectory([a, b])
    _, _, change = t.transitions()[0]
    assert change["hamming"] == 2
    assert change["jaccard"] == pytest.approx(2 / 3)
    assert change["euclidean"] == pytest.approx(sqrt(2))
    assert change["js_nats"] == pytest.approx(log(2) / 2)
    assert change["improved"] == {"missingness:c"}
    assert change["regressed"] == {"missingness:b"}
    assert change["persistent"] == {"missingness:d"}
    assert t.bounds()[0]["missingness:b"] == 1
    assert t.bounds()[1]["missingness:b"] == 0
    assert t.reconcile(b)["references"][0][0] == a.identity
    assert a.compare(a)["hamming"] == 0
    with pytest.raises(ValueError):
        t.add(profile("v3", [True] * 4, name="other"))


@pytest.mark.unit
def test_pareto_and_reference_selection():
    a = profile("a", [True, True, False, False])
    b = profile("b", [True, False, True, False])
    c = profile("c", [True, False, False, False])
    unknown = profile("d", [True] * 4, level="claimed")
    archive = Archive([a, b, c, unknown])
    assert archive.frontier() == [a, b]
    assert archive.frontier(by_dimension=True) == [a, b]
    assert archive.bounds()[0]["missingness:d"] is None
    assert a.compare(unknown)["compared"] == 0
    result = archive.reconcile(c, costs={a.identity: 2})
    assert [i for i, _ in result["references"]] == [b.identity, a.identity]
    assert result["references"][0][1]["missingness:c"].location == "c.log"
    assert result["unresolved"] == {"missingness:d"}
    assert len(archive.reconcile(unknown)["verify"]) == 4
    assert not archive.reconcile(unknown)["references"]
    with pytest.raises(ValueError):
        archive.add(c)
    with pytest.raises(ValueError):
        archive.reconcile(c, costs={a.identity: 0})


@pytest.mark.unit
def test_alignment_and_unverified_sources():
    a = profile("a", [False] * 4)
    b = profile("b", [True] * 4, level="observed")
    assert len(Archive([b]).reconcile(a)["unresolved"]) == 4
    other = replace(b.report.context, policy="new")
    with pytest.raises(ValueError):
        a.compare(Profile(replace(b.report, context=other)))
    with pytest.raises(ValueError):
        Archive().bounds()


@pytest.mark.unit
def test_priorities_and_eligibility():
    a = profile("a", [True] * 4)
    b = profile("b", [False, True, True, True])
    assert b.deficits() == {"missingness": 0.25}
    assert b.actions()[0].key == "missingness:a"
    archive = Archive([a, b])
    assert archive.rank(["missingness"]) == [a]
    with pytest.raises(ValueError):
        archive.rank(["something_else"])


@pytest.mark.unit
def test_unknown_and_applicability_are_distinct():
    a = subject(
        "a", [("correctness", "one", (0, 0)), ("correctness", "two", None)]
    )
    known, unknown = a.criteria
    engine = CompositeEvaluator()
    assert engine.evaluate(a).verdict == "indeterminate"
    b = replace(a, criteria=(known, replace(unknown, applicable=False)))
    assert engine.evaluate(b).verdict == "ready"
    with pytest.raises(ValueError):
        Profile(engine.evaluate(a)).compare(Profile(engine.evaluate(b)))
    with pytest.raises(RuntimeError, match="correctness"):
        engine.evaluate(replace(a, criteria=(replace(known, values=(1,)),)))


@pytest.mark.unit
def test_exhaustive_four_capabilities():
    """Check every ordered pair against independent integer bit masks."""
    states = [
        profile(str(mask), [bool(mask & (1 << i)) for i in range(4)])
        for mask in range(16)
    ]
    assert Archive(states).frontier() == [states[15]]

    def names(mask):
        return {
            "missingness:" + c for i, c in enumerate("abcd") if mask & (1 << i)
        }

    for x, left in enumerate(states):
        for y, right in enumerate(states):
            diff = left.compare(right)
            changed = (x ^ y).bit_count()
            union = 4 - (x & y).bit_count()
            assert diff["hamming"] == changed
            assert diff["jaccard"] == pytest.approx(
                changed / union if union else 0
            )
            assert diff["euclidean"] == pytest.approx(sqrt(changed))
            assert diff["js_nats"] == pytest.approx(log(2) * changed / 4)
            assert diff["improved"] == names(y & ~x)
            assert diff["regressed"] == names(x & ~y)
            assert diff["persistent"] == names(~(x | y))
            assert left.dominates(right) == (x != y and x | y == x)
            if x != y:
                best, worst = Archive([left, right]).bounds()
                assert {k for k, v in best.items() if v} == names(x | y)
                assert {k for k, v in worst.items() if v} == names(x & y)


@pytest.mark.unit
@pytest.mark.parametrize(
    "dimension,invalid",
    [
        ("freshness", (-1, 10)),
        ("freshness", (float("nan"), 0)),
        ("verifiability", (True, 1)),
        ("redundancy", (True, "no")),
        ("coverage", ("false",)),
        ("missingness", (1,)),
    ],
)
def test_invalid_observations_fail_closed(dimension, invalid):
    sample = subject("1", [(dimension, "check", invalid)])
    with pytest.raises(RuntimeError, match=dimension):
        CompositeEvaluator().evaluate(sample)


@pytest.mark.unit
def test_optimal_wave_and_recheck():
    from swarmauri_evaluator_composite import Experiment, plan_wave

    base = profile("base", [False, False, False, True])

    def trial(key, states, resources, **kw):
        return Experiment(
            key,
            base.identity,
            profile(key, states),
            frozenset(resources),
            **kw,
        )

    a = trial("a", [True, True, False, True], "xy", tokens=1000)
    b = trial("b", [True, False, False, True], "x", tokens=400)
    c = trial("c", [False, True, True, True], "y", tokens=600)
    regress = trial("regress", [True, True, True, False], "r")
    values = {k: 1 for k in base.cells()}
    wave = plan_wave(
        base, [a, b, c, regress], values=values, workers=2, token_budget=1000
    )
    assert wave.selected == (b, c)
    assert wave.net_value == 3 and wave.tokens == 1000
    assert wave.accept(profile("merged", [True] * 4)).report.verdict == "ready"
    with pytest.raises(ValueError):
        wave.accept(a.profile)
    with pytest.raises(ValueError):
        wave.accept(regress.profile)
    assert not plan_wave(base, [a, b, c], values=values, workers=2).selected
    assert plan_wave(
        base, [a, b, c], values=values, workers=2, token_budget=999
    ).selected == (c,)
    assert not plan_wave(
        base, [replace(b, tokens=0, cost=1)], values=values, workers=2
    ).selected
    with pytest.raises(ValueError):
        replace(a, tokens=1001)
    with pytest.raises(ValueError):
        plan_wave(
            base,
            [replace(b, baseline=("client", "old"))],
            values=values,
            workers=1,
        )


@pytest.mark.unit
def test_overlap_and_provenance():
    from swarmauri_evaluator_composite import Experiment, plan_wave

    base = profile("v0", [False] * 4)
    a = Experiment(
        "a",
        base.identity,
        profile("v1", [True, True, False, False]),
        frozenset({"one"}),
    )
    b = Experiment(
        "b",
        base.identity,
        profile("v2", [True, False, True, False]),
        frozenset({"two"}),
    )

    def choose(other):
        return plan_wave(
            base, [a, other], workers=2, values={k: 1 for k in base.cells()}
        )

    assert choose(b).net_value == 3
    assert choose(replace(b, reads=a.writes)).selected == (a,)
    assert choose(replace(b, writes=a.writes)).selected == (a,)
    assert choose(
        replace(b, profile=profile("v3", [True] * 4, level="observed"))
    ).selected == (a,)
    assert choose(
        replace(b, profile=profile("v4", [True, True, True, None]))
    ).selected == (a,)


@pytest.mark.unit
def test_separable_selection_orders_by_net_value():
    from swarmauri_evaluator_composite import Experiment, plan_wave

    base = profile("v0", [False] * 4)
    trials = [
        Experiment(
            str(i),
            base.identity,
            profile(str(i), [j == i for j in range(4)]),
            frozenset({str(i)}),
        )
        for i in range(4)
    ]
    values = dict(zip(sorted(base.cells()), [1, 5, 2, 7], strict=True))
    wave = plan_wave(base, trials, workers=2, values=values)
    assert wave.selected == (trials[3], trials[1])
    assert wave.net_value == 12
    assert wave.tokens == 0
    assert plan_wave(base, trials, workers=4, values={}).selected == ()


@pytest.mark.unit
def test_downgraded_prior_verification_is_not_an_improvement():
    from swarmauri_evaluator_composite import Experiment, plan_wave

    base = profile("before", [True, False, False, False])
    after = subject(
        "after", [("missingness", key, (key in "ab",)) for key in "abcd"]
    )
    first = after.criteria[0]
    after = replace(
        after,
        criteria=(
            replace(first, evidence=replace(first.evidence, level="observed")),
            *after.criteria[1:],
        ),
    )
    profile_after = Profile.from_result(CompositeEvaluator().evaluate(after))
    trial = Experiment(
        "change", base.identity, profile_after, frozenset({"x"})
    )
    assert not plan_wave(
        base, [trial], values=dict.fromkeys(base.cells(), 1), workers=1
    ).selected
