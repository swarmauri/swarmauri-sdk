from typing import Literal, Generic, TypeVar
from swarmauri_core.analyzers.IAnalyzer import IAnalyzer
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class AnalyzerBase(
    IAnalyzer[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.ANALYZER.value
    type: Literal["AnalyzerBase"] = "AnalyzerBase"  # type: ignore[assignment]
