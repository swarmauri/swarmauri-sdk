from swarmauri_core.divergences import IDivergence
from swarmauri_divergence_bregman import BregmanDivergence

measurement = BregmanDivergence(
    potential_fn=lambda x: sum(v * v for v in x),
    gradient_fn=lambda x: [2 * v for v in x],
)
x, y = [1, 2], [3, 4]


def compare(provider: IDivergence, baseline, observed):
    return provider.evaluate(baseline, observed)


print(compare(measurement, x, y))
print(measurement.evaluate(y, x))
print(measurement.evaluate_many([x], [x, y]))
