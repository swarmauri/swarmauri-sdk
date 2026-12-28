from swarmauri_measurement_confusionmatrix import ConfusionMatrixMeasurement

print(ConfusionMatrixMeasurement().evaluate([1], [1], range(4)).true_negative)
