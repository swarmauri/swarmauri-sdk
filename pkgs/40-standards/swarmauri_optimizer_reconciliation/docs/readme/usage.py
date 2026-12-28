from swarmauri_optimizer_reconciliation import ReconciliationOptimizer

print(
    sorted(
        ReconciliationOptimizer().optimize(
            {}, target={"x": None}, verified={}
        )["verify"]
    )
)
