from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_measurementrecords_default import ConfusionMatrix

print(RecallMeasurement().evaluate(ConfusionMatrix(3, 1, 3)))
