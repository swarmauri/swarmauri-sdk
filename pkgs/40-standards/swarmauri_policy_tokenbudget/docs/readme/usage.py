from swarmauri_policy_tokenbudget import TokenBudgetPolicy
from tempfile import TemporaryDirectory
from pathlib import Path
from swarmauri_guardrailrecords_default import GuardrailContext

with TemporaryDirectory() as temp:
    policy = TokenBudgetPolicy(ledger=Path(temp) / "budget.sqlite")
    print(
        policy.evaluate(
            GuardrailContext(
                "generate", metadata={"input_tokens": 601, "max_tokens": 400}
            )
        ).allowed
    )
