from swarmauri_measurement_confusionmatrix import ConfusionMatrixMeasurement

print(
    ConfusionMatrixMeasurement()
    .evaluate(["a", "a"], ["a", "b"])
    .false_negative
)
