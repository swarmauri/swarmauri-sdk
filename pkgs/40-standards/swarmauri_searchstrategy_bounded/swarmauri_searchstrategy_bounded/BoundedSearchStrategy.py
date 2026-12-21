from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)
from itertools import islice
from pydantic import Field


@ComponentBase.register_type(SearchStrategyBase, "BoundedSearchStrategy")
class BoundedSearchStrategy(SearchStrategyBase):
    """Limit candidate consumption even for an infinite input
    stream."""

    type: Literal["BoundedSearchStrategy"] = "BoundedSearchStrategy"
    limit: int = Field(ge=0, strict=True)

    def propose(self, context):
        return islice(context, self.limit)
