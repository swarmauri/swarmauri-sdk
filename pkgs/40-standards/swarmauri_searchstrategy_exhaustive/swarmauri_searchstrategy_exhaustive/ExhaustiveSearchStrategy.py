from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)


@ComponentBase.register_type(SearchStrategyBase, "ExhaustiveSearchStrategy")
class ExhaustiveSearchStrategy(SearchStrategyBase):
    """Visit each distinct hashable candidate once in input order."""

    type: Literal["ExhaustiveSearchStrategy"] = "ExhaustiveSearchStrategy"

    def propose(self, context):
        seen = set()
        for item in context:
            if item not in seen:
                seen.add(item)
                yield item
