from swarmauri_evaluator_watermark_composite import WatermarkCompositeEvaluator
from swarmauri_base.evaluators.ThresholdEvaluatorBase import AssessmentResult

item = AssessmentResult.combine("fidelity", {"ssim": "pass"})
result = WatermarkCompositeEvaluator().evaluate([item])
assert result.status == "pass"
print(result.status)
