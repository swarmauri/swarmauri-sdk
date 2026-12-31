from swarmauri_evaluator_noninferiority import NoninferiorityEvaluator

provider = NoninferiorityEvaluator()
print(
    provider.evaluate(
        {i: (False, True) for i in range(60)}, margin=0.05
    ).status
)
