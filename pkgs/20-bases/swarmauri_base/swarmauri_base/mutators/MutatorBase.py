from typing import Literal, Generic, TypeVar
from swarmauri_core.mutators.IMutator import IMutator
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class MutatorBase(IMutator[Request, Response], _Component[Request, Response]):
    resource: str = ResourceTypes.MUTATOR.value
    type: Literal["MutatorBase"] = "MutatorBase"  # type: ignore[assignment]
