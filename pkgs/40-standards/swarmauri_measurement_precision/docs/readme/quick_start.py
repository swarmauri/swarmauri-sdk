from swarmauri_measurement_precision import PrecisionMeasurement
from swarmauri_measurementrecords_default import ConfusionMatrix

print(PrecisionMeasurement().evaluate(ConfusionMatrix(3, 1, 3)))
