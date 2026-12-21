from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distributions.DistributionBase import DistributionBase
from pydantic import Field


@ComponentBase.register_type(DistributionBase, "BernoulliDistribution")
class BernoulliDistribution(DistributionBase):
    """Represent two possible outcomes with a fixed probability of
    success."""

    type: Literal["BernoulliDistribution"] = "BernoulliDistribution"
    p: float = Field(ge=0, le=1, allow_inf_nan=False, frozen=True)

    def support(self):
        return (1, 0)

    def probability(self, value):
        return self.p if value == 1 else 1 - self.p if value == 0 else 0.0
