from decimal import Decimal

from swarmauri_guardrail_cost import CostGuardrail

policy = CostGuardrail(budget="10.00", currency="USD")

hold = policy.reserve("2.50")
policy.commit(hold, "2.25")
assert policy.remaining_budget() == Decimal("7.75")
