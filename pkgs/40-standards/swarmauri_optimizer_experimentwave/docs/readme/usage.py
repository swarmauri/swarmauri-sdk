from swarmauri_optimizer_experimentwave import ExperimentWaveOptimizer

print(
    ExperimentWaveOptimizer().optimize(
        {"A": {"gains": ["a"], "tokens": 2}}, values={"a": 4}, workers=1
    )["selected"]
)
