from swarmauri_measurement_knowledgegap import KnowledgeGapMeasurement

print(
    KnowledgeGapMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
