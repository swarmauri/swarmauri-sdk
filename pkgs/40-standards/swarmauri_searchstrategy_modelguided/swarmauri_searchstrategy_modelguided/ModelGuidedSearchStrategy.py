from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)
from itertools import islice
from pydantic import Field


@ComponentBase.register_type(SearchStrategyBase, "ModelGuidedSearchStrategy")
class ModelGuidedSearchStrategy(SearchStrategyBase):
    """Request one bounded proposal batch and retain only legal
    distinct candidates."""

    type: Literal["ModelGuidedSearchStrategy"] = "ModelGuidedSearchStrategy"
    limit: int = Field(gt=0, strict=True)

    def propose(self, context, *, generate, allowed):
        seen = set()
        for item in islice(generate(context), self.limit):
            if item not in seen and allowed(item):
                seen.add(item)
                yield item
