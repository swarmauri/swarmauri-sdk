from typing import Literal
from pydantic import Field
from swarmauri_core.search_strategies import ISearchStrategy
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class SearchStrategyBase(ISearchStrategy, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.SEARCHSTRATEGY.value, frozen=True
    )
    type: Literal["SearchStrategyBase"] = "SearchStrategyBase"
