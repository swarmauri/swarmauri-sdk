"""Score snapshot, independent of the evaluated program instance."""

from typing import Any
from pydantic import BaseModel, ConfigDict


class EvalResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    score: float
    metadata: dict[str, Any]
