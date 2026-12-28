from swarmauri_evaluationrecords_default import (
    CheckResult,
    EvaluationContext,
    EvaluationObservation,
    EvaluationResult,
    Evidence,
    Expectation,
    SubjectRef,
    result_schema,
)

subject = SubjectRef("package", "client", "rev-42")
context = EvaluationContext(subject, "public API", "release", "review-1")
evidence = Evidence("test.log", "rev-42", "unit test", "verified")
check = CheckResult(
    Expectation("export", "Client is public", "package contract"),
    "pass",
    "Client imported successfully",
    EvaluationObservation("Client", evidence),
)
report = EvaluationResult(context, "ready", (check,), {"pass": 1}, 1.0)
assert result_schema.validate_json(result_schema.dump_json(report)) == report

summary = report.revised(children=(report,), score=1.0, scale="fraction")
restored = result_schema.validate_json(result_schema.dump_json(summary))
assert restored.children[0].children[0].criterion.mandatory
assert restored.to_payload()["context"]["subject"]["revision"] == "rev-42"
assert report.score is None
