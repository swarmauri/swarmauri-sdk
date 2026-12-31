from swarmauri_evaluator_reader_comprehension import (
    ReaderComprehensionEvaluator,
)

provider = ReaderComprehensionEvaluator()
print(provider.evaluate({}).status)
