from swarmauri_optimizer_reconciliation import ReconciliationOptimizer

print(
    ReconciliationOptimizer().optimize(
        {"A": {"x": True}}, target={"x": False}, verified={"A": ["x"]}
    )["selected"][0][0]
)
