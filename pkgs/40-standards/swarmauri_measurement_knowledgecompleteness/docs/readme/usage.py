from swarmauri_measurement_knowledgecompleteness import (
    KnowledgeCompletenessMeasurement,
)

print(
    KnowledgeCompletenessMeasurement().evaluate([{"a": False, "b": False}] * 2)
)
