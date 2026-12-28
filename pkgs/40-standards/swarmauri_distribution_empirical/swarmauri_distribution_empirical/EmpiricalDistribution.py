from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distributions.DistributionBase import DistributionBase
from pydantic import Field


@ComponentBase.register_type(DistributionBase, "EmpiricalDistribution")
class EmpiricalDistribution(DistributionBase):
    """Estimate probability mass from repeated observations."""

    type: Literal["EmpiricalDistribution"] = "EmpiricalDistribution"
    samples: tuple[str | int | float, ...] = Field(min_length=1, frozen=True)

    def support(self):
        return tuple(dict.fromkeys(self.samples))

    def probability(self, value):
        return self.samples.count(value) / len(self.samples)
