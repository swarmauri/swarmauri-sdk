from swarmauri_optimizer_weightedsetcover import WeightedSetCoverOptimizer

print(
    WeightedSetCoverOptimizer().optimize(
        {"X": [1], "Y": [1, 2]}, universe=[1, 2]
    )["selected"][0][0]
)
