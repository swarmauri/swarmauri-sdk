from swarmauri_metric_euclidean import EuclideanMetric

metric = EuclideanMetric()
assert metric.distance([0, 0], [3, 4]) == 5
