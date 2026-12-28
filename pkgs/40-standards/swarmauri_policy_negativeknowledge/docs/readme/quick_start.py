from swarmauri_policy_negativeknowledge import NegativeKnowledgePolicy
from swarmauri_standard.records.guardrails import GuardrailContext

policy = NegativeKnowledgePolicy(scope="v1", rejected=frozenset({"bad"}))
print(
    policy.evaluate(
        GuardrailContext("propose", "bad", metadata={"scope": "v1"})
    ).allowed
)
