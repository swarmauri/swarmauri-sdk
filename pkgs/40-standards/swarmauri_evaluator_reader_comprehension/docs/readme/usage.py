from swarmauri_evaluator_reader_comprehension import (
    ReaderComprehensionEvaluator,
)

provider = ReaderComprehensionEvaluator()
print(
    provider.evaluate({("r", "t"): ((0.5, True, 12), (1, True, 10))})
    .changes["seconds"]
    .estimate
)
