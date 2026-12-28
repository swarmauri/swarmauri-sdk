from typing import Literal
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_policy_negativeknowledge import NegativeKnowledgePolicy
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)


@ComponentBase.register_type(
    SearchStrategyBase, "NegativeKnowledgeSearchStrategy"
)
class NegativeKnowledgeSearchStrategy(SearchStrategyBase):
    """Skip disproven edits only in the matching archived
    evaluation context."""

    type: Literal["NegativeKnowledgeSearchStrategy"] = (
        "NegativeKnowledgeSearchStrategy"
    )

    def propose(self, context, *, archive, scope, key=str):
        for edit in context:
            identity = key(edit)
            if isinstance(archive, NegativeKnowledgePolicy):
                allowed = archive.evaluate(
                    GuardrailContext(
                        "propose", identity, metadata={"scope": scope}
                    )
                ).allowed
            else:
                allowed = not archive.excludes(identity, scope)
            if allowed:
                yield edit
