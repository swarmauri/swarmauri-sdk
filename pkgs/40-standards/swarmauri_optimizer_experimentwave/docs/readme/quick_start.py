from swarmauri_optimizer_experimentwave import ExperimentWaveOptimizer

print(
    ExperimentWaveOptimizer().optimize(
        {"A": {"gains": ["a"]}}, values={"a": 4}, workers=1
    )["net"]
)
