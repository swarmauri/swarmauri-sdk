from swarmauri_policy_negativeknowledge import NegativeKnowledgePolicy
from swarmauri_guardrailrecords_default import GuardrailContext

policy = NegativeKnowledgePolicy(scope="v1", rejected=frozenset({"bad"}))
print(
    policy.evaluate(
        GuardrailContext("propose", "bad", metadata={"scope": "v2"})
    ).allowed
)
