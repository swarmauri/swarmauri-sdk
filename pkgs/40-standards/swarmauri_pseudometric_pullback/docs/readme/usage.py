from swarmauri_pseudometric_pullback import PullbackPseudometric

measurement = PullbackPseudometric(
    transform=lambda x: x[:2],
    metric=lambda a, b: sum(abs(i - j) for i, j in zip(a, b, strict=True)),
)
x, y = [1, 2, 3], [1, 2, 9]
print(measurement.evaluate_many([x], [x, y]))
