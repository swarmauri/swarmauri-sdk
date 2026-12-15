from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric

distance = WassersteinMetric().distance(
    EmpiricalMeasure([0, 2]), EmpiricalMeasure([1, 3])
)
assert distance == 1.0
print(distance)
