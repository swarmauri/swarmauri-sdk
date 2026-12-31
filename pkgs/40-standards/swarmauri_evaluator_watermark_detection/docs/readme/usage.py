from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator

policy = WatermarkDetectionEvaluator()
assert policy.interval(0, 0.00006).status == "unknown"
assert policy.interval(0, 0.00000095).status == "pass"
assert policy.interval(0.000004, 0.00012).status == "fail"
