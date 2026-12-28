from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_base.measurements.classification import ConfusionMatrix

print(RecallMeasurement().evaluate(ConfusionMatrix(3, 1, 3)))
