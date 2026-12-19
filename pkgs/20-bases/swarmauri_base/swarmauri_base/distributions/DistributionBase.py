from typing import Literal
from pydantic import Field
from swarmauri_core.distributions import IDistribution
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class DistributionBase(IDistribution, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.DISTRIBUTION.value, frozen=True
    )
    type: Literal["DistributionBase"] = "DistributionBase"
