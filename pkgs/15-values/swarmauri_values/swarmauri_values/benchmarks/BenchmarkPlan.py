from pydantic import BaseModel, ConfigDict, Field
from swarmauri_values.experiments import ExperimentPlan


class BenchmarkPlan(BaseModel):
    """Portable task inputs without an executable experiment."""

    model_config = ConfigDict(frozen=True, extra="forbid")
    tasks: tuple[ExperimentPlan, ...] = Field(min_length=1)
