from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric

distance = WassersteinMetric().distance(
    EmpiricalMeasure([1, 2]), EmpiricalMeasure([2, 1, 2, 1])
)
assert distance == 0.0
print(distance)
