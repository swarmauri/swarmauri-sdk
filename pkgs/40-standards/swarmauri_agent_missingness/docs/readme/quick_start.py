from swarmauri_agent_missingness import DataCheck, MissingnessAgent

agent = MissingnessAgent()
report = agent.exec(
    DataCheck(data=[{"id": 1, "email": "a@example.org"}, {"id": 2}])
)
print(report.gaps)
print(report.euclidean_distance, report.js_divergence_nats)
print(report.percentage)
