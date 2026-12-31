from swarmauri_optimizer_pareto_archive import ParetoArchiveOptimizer

provider = ParetoArchiveOptimizer()
print(provider.evaluate({"a": (1,), "b": (2,)}, directions=("min",)).history)
