from typing import Literal, Generic, TypeVar
from swarmauri_core.selectors.ISelector import ISelector
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class SelectorBase(
    ISelector[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.SELECTOR.value
    type: Literal["SelectorBase"] = "SelectorBase"  # type: ignore[assignment]
