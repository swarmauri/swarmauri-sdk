from typing import Literal, Generic, TypeVar
from swarmauri_core.recombinators.IRecombinator import IRecombinator
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class RecombinatorBase(
    IRecombinator[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.RECOMBINATOR.value
    type: Literal["RecombinatorBase"] = "RecombinatorBase"  # type: ignore[assignment]
