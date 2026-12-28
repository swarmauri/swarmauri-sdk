from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_base.measurements import ConfusionMatrix

print(RecallMeasurement().evaluate(ConfusionMatrix(0, 0, 0)))
