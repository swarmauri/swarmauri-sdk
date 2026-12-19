from swarmauri_optimizer_utility import UtilityOptimizer

print(
    UtilityOptimizer().optimize(
        {"A": {"costs": {"time": 2}, "benefits": {"gain": 3}}},
        weights={"time": 1, "gain": 1},
        limits={"time": 2},
    )["selected"]
)
