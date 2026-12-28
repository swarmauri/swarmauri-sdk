from swarmauri_core.divergences import IDivergence
from swarmauri_divergence_itakura_saito import ItakuraSaitoDivergence

measurement = ItakuraSaitoDivergence()
x, y = [2], [1]


def compare(provider: IDivergence, baseline, observed):
    return provider.evaluate(baseline, observed)


print(compare(measurement, x, y))
print(measurement.evaluate(y, x))
print(measurement.evaluate_many([x], [x, y]))
