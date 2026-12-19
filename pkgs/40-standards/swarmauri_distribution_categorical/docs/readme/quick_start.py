from swarmauri_distribution_categorical import CategoricalDistribution

print(
    CategoricalDistribution(labels=["a", "b"], weights=[0.3, 0.7]).probability(
        "b"
    )
)
