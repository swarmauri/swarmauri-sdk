from swarmauri_metric_jensenshannon import JensenShannonMetric

print(round(JensenShannonMetric().evaluate([0, 1], [1, 0]), 4))
