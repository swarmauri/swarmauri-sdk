from swarmauri_evaluator_content_evidence import ContentEvidenceEvaluator
from swarmauri_evaluator_content_evidence import Content

print(
    ContentEvidenceEvaluator().evaluate(Content("x", "1", (True,), 2)).verdict
)
