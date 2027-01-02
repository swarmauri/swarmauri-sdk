from typing import Literal, Generic, TypeVar
from swarmauri_core.evolution.IEvolutionEngine import IEvolutionEngine
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class EvolutionEngineBase(
    IEvolutionEngine[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.EVOLUTION_ENGINE.value
    type: Literal["EvolutionEngineBase"] = "EvolutionEngineBase"  # type: ignore[assignment]
