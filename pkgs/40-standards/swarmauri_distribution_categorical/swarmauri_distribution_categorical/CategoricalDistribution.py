from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distributions.DistributionBase import DistributionBase
from pydantic import Field, model_validator
from swarmauri_base.measurements.information import probabilities


@ComponentBase.register_type(DistributionBase, "CategoricalDistribution")
class CategoricalDistribution(DistributionBase):
    """Look up probability mass by distinct category labels."""

    type: Literal["CategoricalDistribution"] = "CategoricalDistribution"
    labels: tuple[str, ...] = Field(frozen=True)
    weights: tuple[float, ...] = Field(frozen=True)

    @model_validator(mode="after")
    def validate_mass(self):
        probabilities(self.weights)
        if len(set(self.labels)) != len(self.labels) or len(
            self.labels
        ) != len(self.weights):
            raise ValueError("Expected distinct labels aligned with weights")
        return self

    def support(self):
        return self.labels

    def probability(self, value):
        return (
            self.weights[self.labels.index(value)]
            if value in self.labels
            else 0.0
        )
