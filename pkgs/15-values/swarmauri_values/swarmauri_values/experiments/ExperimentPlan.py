from pydantic import BaseModel, ConfigDict, field_validator


class ExperimentPlan(BaseModel):
    """Candidate identities only. Evaluation callbacks stay on the runner."""

    model_config = ConfigDict(frozen=True, extra="forbid")
    candidates: tuple[str, ...]

    @field_validator("candidates")
    @classmethod
    def distinct(cls, values):
        if not values or not all(values) or len(set(values)) != len(values):
            raise ValueError("Require distinct nonempty candidates")
        return values
