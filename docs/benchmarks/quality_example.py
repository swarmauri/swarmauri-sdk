"""Compare two illustrative API revisions. No network or external data."""

from swarmauri_evaluationrecords_default import (
    EvaluationContext,
    Evidence,
    Expectation,
    SubjectRef,
)
from swarmauri_evaluator_composite import (
    Assessment,
    CompositeEvaluator,
    Criterion,
    Profile,
    Trajectory,
)


def snapshot(revision, registered, documented):
    context = EvaluationContext(
        SubjectRef("package", "example", revision),
        "public API",
        "release-v1",
        revision,
    )
    facts = [
        ("missingness", "registration", (registered,)),
        ("missingness", "guide", (documented,)),
        ("correctness", "lookup", ("ok", "ok")),
        ("consistency", "version", ("v1", "v1")),
        ("coverage", "lookup", (True,)),
        ("conformance", "license", (True,)),
        ("freshness", "test log", (60, 300)),
        ("redundancy", "mapping", (False, False)),
        ("drift", "signature", ("query", "query")),
        ("verifiability", "example", (True, True)),
    ]
    return Assessment(
        context,
        tuple(
            Criterion(
                dimension,
                Expectation(key, "Satisfy " + dimension, "release-v1"),
                Evidence(key + ".log", revision, "fixture", "verified"),
                values,
            )
            for dimension, key, values in facts
        ),
    )


def main():
    evaluator = CompositeEvaluator()
    history = Trajectory()
    for record in (
        snapshot("v1", True, False),
        snapshot("v2", False, True),
        snapshot("v3", True, True),
    ):
        result = evaluator.evaluate(record)
        profile = Profile.from_result(result)
        if record.context.subject.revision == "v2":
            plan = history.reconcile(profile)
            print("Review reference", plan["references"][0][0])
        history.add(profile)
        print(profile.identity, result.verdict, result.measurements["missingness"])

    for previous, current, change in history.transitions():
        print(previous, current)
        print("Improved", sorted(change["improved"]))
        print("Regressed", sorted(change["regressed"]))
    print("Frontier", [p.identity for p in history.frontier()])


if __name__ == "__main__":
    main()
