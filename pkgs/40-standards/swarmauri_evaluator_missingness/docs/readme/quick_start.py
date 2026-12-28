from swarmauri_evaluator_missingness import DataCheck, MissingnessEvaluator

agent = MissingnessEvaluator()
report = agent.evaluate(
    DataCheck(data=[{"id": 1, "email": "a@example.org"}, {"id": 2}])
)
print(report.gaps)
print(report.euclidean_distance, report.js_divergence_nats)
print(report.percentage)
