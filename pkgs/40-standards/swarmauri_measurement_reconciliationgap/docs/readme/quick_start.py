from swarmauri_measurement_reconciliationgap import (
    ReconciliationGapMeasurement,
)

print(
    ReconciliationGapMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
