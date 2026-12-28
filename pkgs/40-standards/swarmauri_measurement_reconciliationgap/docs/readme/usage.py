from swarmauri_measurement_reconciliationgap import (
    ReconciliationGapMeasurement,
)

print(ReconciliationGapMeasurement().evaluate([{"a": False, "b": False}] * 2))
