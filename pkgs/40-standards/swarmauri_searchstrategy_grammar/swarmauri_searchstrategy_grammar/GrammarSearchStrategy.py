from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)
from itertools import product


@ComponentBase.register_type(SearchStrategyBase, "GrammarSearchStrategy")
class GrammarSearchStrategy(SearchStrategyBase):
    """Enumerate a finite product of named grammar slots subject to
    a predicate."""

    type: Literal["GrammarSearchStrategy"] = "GrammarSearchStrategy"

    def propose(self, context, *, allowed=None):
        if not context:
            raise ValueError("Expected at least one slot")
        for values in product(*context.values()):
            row = dict(zip(context, values, strict=True))
            if allowed is None or allowed(row):
                yield row
