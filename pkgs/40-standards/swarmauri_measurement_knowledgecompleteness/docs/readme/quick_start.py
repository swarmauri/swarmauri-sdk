from swarmauri_measurement_knowledgecompleteness import (
    KnowledgeCompletenessMeasurement,
)

print(
    KnowledgeCompletenessMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
