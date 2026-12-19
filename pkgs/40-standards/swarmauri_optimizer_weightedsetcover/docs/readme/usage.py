from swarmauri_optimizer_weightedsetcover import WeightedSetCoverOptimizer

print(
    sorted(
        WeightedSetCoverOptimizer().optimize({}, universe=["api"])[
            "unresolved"
        ]
    )
)
