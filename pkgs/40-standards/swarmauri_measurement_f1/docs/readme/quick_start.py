from swarmauri_measurement_f1 import F1Measurement
from swarmauri_base.measurements.classification import ConfusionMatrix

print(F1Measurement().evaluate(ConfusionMatrix(3, 1, 3)))
