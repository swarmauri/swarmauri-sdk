from typing import Literal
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
            if not archive.excludes(key(edit), scope):
                yield edit
