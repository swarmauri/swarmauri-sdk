from swarmauri_measurement_precision import PrecisionMeasurement
from swarmauri_base.measurements.classification import ConfusionMatrix

print(PrecisionMeasurement().evaluate(ConfusionMatrix(0, 0, 0)))
