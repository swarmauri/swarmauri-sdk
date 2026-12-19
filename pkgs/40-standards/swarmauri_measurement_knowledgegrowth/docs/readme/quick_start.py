from swarmauri_measurement_knowledgegrowth import KnowledgeGrowthMeasurement

print(
    KnowledgeGrowthMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
