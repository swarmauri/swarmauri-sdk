from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.rate_limits.IRateLimit import IRateLimit

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class RateLimitBase(IRateLimit, ComponentBase):
    """Common identity for rate limiting policies."""

    resource: str | None = Field(
        default=ResourceTypes.RATE_LIMIT.value, frozen=True
    )
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["RateLimitBase"] = "RateLimitBase"
