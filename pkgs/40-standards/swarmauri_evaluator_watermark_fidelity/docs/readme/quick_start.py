from swarmauri_evaluator_watermark_fidelity import WatermarkFidelityEvaluator

policy = WatermarkFidelityEvaluator(thresholds={"psnr": 40.0})
result = policy.evaluate({"psnr": 40.0})
assert result.status == "pass"
print(result.status)
