from swarmauri_optimizer_pareto import ParetoOptimizer

print(ParetoOptimizer().optimize({"A": [1, 0], "B": [0, 1], "C": [0, 0]}))
