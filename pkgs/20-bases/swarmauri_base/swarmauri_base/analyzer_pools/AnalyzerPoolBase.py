from typing import Literal, Generic, TypeVar
from swarmauri_core.analyzer_pools.IAnalyzerPool import IAnalyzerPool
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class AnalyzerPoolBase(
    IAnalyzerPool[Request, Response], _Component[Request, Response]
):
    resource: str | None = ResourceTypes.ANALYZER_POOL.value
    type: Literal["AnalyzerPoolBase"] = "AnalyzerPoolBase"
