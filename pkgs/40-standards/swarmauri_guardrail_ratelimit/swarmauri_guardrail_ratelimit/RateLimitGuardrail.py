from threading import Lock
from typing import Literal

from pydantic import Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase, GuardrailDenied
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_ratelimit_tokenbucket import TokenBucketRateLimit


@ComponentBase.register_type(GuardrailBase, "RateLimitGuardrail")
class RateLimitGuardrail(GuardrailBase):
    """Limit admissions using a shared in-process token bucket."""

    type: Literal["RateLimitGuardrail"] = "RateLimitGuardrail"

    capacity: int = Field(gt=0, strict=True, frozen=True)
    refill_rate: float = Field(
        ge=0, allow_inf_nan=False, strict=True, frozen=True
    )
    _lock: Lock = PrivateAttr(default_factory=Lock)
    _bucket: TokenBucketRateLimit = PrivateAttr()

    def model_post_init(self, context: object) -> None:
        super().model_post_init(context)
        self._bucket = TokenBucketRateLimit(
            capacity=self.capacity, refill_rate=self.refill_rate
        )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        units = context.metadata.get("units", 1)
        if type(units) is not int or units < 1:
            return GuardrailResult(False, "Invalid rate limit units")
        with self._lock:
            if units > self._bucket.available_tokens():
                return GuardrailResult(False, "Rate limit exceeded")
        return GuardrailResult(True)

    def claim(self, context: IGuardrailContext) -> None:
        """Atomically recheck and debit quota on admission."""
        units = context.metadata.get("units", 1)
        with self._lock:
            if (
                type(units) is not int
                or units < 1
                or not self._bucket.allow(units)
            ):
                raise GuardrailDenied(
                    GuardrailResult(False, "Rate limit exceeded")
                )
