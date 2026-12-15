from swarmauri_core.divergences import IDivergence
from swarmauri_divergence_pearson_chi_squared import (
    PearsonChiSquaredDivergence,
)

measurement = PearsonChiSquaredDivergence()
x, y = [0.9, 0.1], [0.5, 0.5]


def compare(provider: IDivergence, baseline, observed):
    return provider.divergence(baseline, observed)


print(compare(measurement, x, y))
print(measurement.reverse_divergence(x, y))
print(measurement.divergences([x], [x, y]))
