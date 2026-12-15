from swarmauri_core.divergences import IDivergence
from swarmauri_divergence_itakura_saito import ItakuraSaitoDivergence

measurement = ItakuraSaitoDivergence()
x, y = [2], [1]


def compare(provider: IDivergence, baseline, observed):
    return provider.divergence(baseline, observed)


print(compare(measurement, x, y))
print(measurement.reverse_divergence(x, y))
print(measurement.divergences([x], [x, y]))
