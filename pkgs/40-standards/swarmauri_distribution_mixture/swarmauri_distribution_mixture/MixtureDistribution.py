from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distributions.DistributionBase import DistributionBase
from math import fsum
from pydantic import Field, model_validator
from swarmauri_base.measurements.information import probabilities


@ComponentBase.register_type(DistributionBase, "MixtureDistribution")
class MixtureDistribution(DistributionBase):
    """Combine finite distributions by label with normalized
    nonnegative weights."""

    type: Literal["MixtureDistribution"] = "MixtureDistribution"
    distributions: tuple[DistributionBase, ...] = Field(frozen=True)
    weights: tuple[float, ...] = Field(frozen=True)

    @model_validator(mode="after")
    def validate_components(self):
        probabilities(self.weights)
        if len(self.distributions) != len(self.weights):
            raise ValueError("Expected a weight for each component")
        return self

    def support(self):
        return tuple(
            dict.fromkeys(v for d in self.distributions for v in d.support())
        )

    def probability(self, value):
        return fsum(
            w * d.probability(value)
            for w, d in zip(self.weights, self.distributions, strict=True)
        )
