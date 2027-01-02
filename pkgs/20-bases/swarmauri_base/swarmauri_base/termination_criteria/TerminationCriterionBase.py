from typing import Literal, Generic, TypeVar
from swarmauri_core.termination_criteria.ITerminationCriterion import (
    ITerminationCriterion,
)
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class TerminationCriterionBase(
    ITerminationCriterion[Request, Response], _Component[Request, Response]
):
    resource: str = ResourceTypes.TERMINATION_CRITERION.value
    type: Literal["TerminationCriterionBase"] = "TerminationCriterionBase"  # type: ignore[assignment]
