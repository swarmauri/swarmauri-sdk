from swarmauri_evaluator_watermark_fidelity import WatermarkFidelityEvaluator

policy = WatermarkFidelityEvaluator(thresholds={"psnr": 40.0})
result = policy.evaluate({"psnr": 39.9})
assert result.status == "fail"
print(result.status)
