from typing import Literal, Generic, TypeVar
from swarmauri_core.mutation_strategies.IMutationStrategy import (
    IMutationStrategy,
)
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class MutationStrategyBase(
    IMutationStrategy[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.MUTATION_STRATEGY.value
    type: Literal["MutationStrategyBase"] = "MutationStrategyBase"  # type: ignore[assignment]
