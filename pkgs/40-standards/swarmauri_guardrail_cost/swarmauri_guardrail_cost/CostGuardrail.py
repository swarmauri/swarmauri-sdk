import time
from decimal import Decimal, InvalidOperation, localcontext
from threading import Lock
from typing import Annotated, Literal
from uuid import UUID, uuid4

from pydantic import (
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    PrivateAttr,
    model_validator,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


def _amount(value: object, *, digits: int = 27) -> Decimal:
    """Accept exact, nonnegative amounts with up to nine fractional digits."""
    if isinstance(value, bool) or not isinstance(value, (Decimal, int, str)):
        raise ValueError("Use a decimal string, integer or Decimal")
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Invalid cost") from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError("Amounts must be finite and nonnegative")
    if amount.as_tuple().exponent < -9 or amount.adjusted() >= digits:
        raise ValueError("Amount exceeds the supported precision")
    return amount


Money = Annotated[Decimal, BeforeValidator(_amount)]


class _Ledger(BaseModel):
    """Immutable snapshot. Replace the entire ledger at settlement."""

    model_config = ConfigDict(frozen=True, extra="forbid")
    start: float = Field(default_factory=time.time, allow_inf_nan=False)
    spent: Annotated[
        Decimal, BeforeValidator(lambda v: _amount(v, digits=50))
    ] = Decimal(0)
    holds: tuple[tuple[UUID, Money], ...] = ()

    @model_validator(mode="after")
    def unique_holds(self):
        if len(dict(self.holds)) != len(self.holds):
            raise ValueError("Duplicate reservation")
        return self


@ComponentBase.register_type(GuardrailBase, "CostGuardrail")
class CostGuardrail(GuardrailBase):
    """Enforce one in-process budget, optionally renewed in fixed windows."""

    type: Literal["CostGuardrail"] = "CostGuardrail"
    budget: Money = Field(frozen=True)
    currency: str = Field(default="USD", pattern="^[A-Z]{3}$", frozen=True)
    reset_interval: float | None = Field(
        default=None, gt=0, allow_inf_nan=False, strict=True, frozen=True
    )
    ledger: _Ledger = Field(default_factory=_Ledger, frozen=True)
    _lock: Lock = PrivateAttr(default_factory=Lock)

    def _window(self) -> _Ledger:
        """Carry outstanding holds into the current window."""
        state = self.ledger
        if self.reset_interval is None:
            return state
        elapsed = time.time() - state.start
        if elapsed < self.reset_interval:
            return state
        windows = elapsed // self.reset_interval
        return _Ledger(
            start=state.start + windows * self.reset_interval,
            holds=state.holds,
        )

    def _remaining(self, state: _Ledger) -> Decimal:
        with localcontext() as ctx:
            ctx.prec = 60
            total = sum((amount for _, amount in state.holds), state.spent)
            return max(Decimal(0), self.budget - total)

    def remaining_budget(self) -> Decimal:
        """Return available funds after accounting for outstanding holds."""
        with self._lock:
            return self._remaining(self._window())

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        """Check currency and estimated_cost without reserving any funds."""
        if context.metadata.get("currency") != self.currency:
            return GuardrailResult(False, "Missing or mismatched currency")
        try:
            estimate = _amount(context.metadata.get("estimated_cost"))
        except ValueError:
            return GuardrailResult(False, "Missing or invalid estimated_cost")
        available = self.remaining_budget()
        allowed = estimate <= available
        return GuardrailResult(
            allowed,
            None if allowed else "Insufficient budget",
            {"remaining": str(available), "currency": self.currency},
        )

    def reserve(self, estimated_cost: Decimal | str | int) -> UUID:
        """Hold funds atomically or raise ValueError."""
        estimate = _amount(estimated_cost)
        with self._lock:
            state = self._window()
            if estimate > self._remaining(state):
                raise ValueError("Insufficient budget")
            token = uuid4()
            updated = state.model_copy(
                update={"holds": (*state.holds, (token, estimate))}
            )
            object.__setattr__(self, "ledger", updated)
            return token

    def commit(
        self, reservation: UUID, actual_cost: Decimal | str | int
    ) -> None:
        """Record the actual charge once, including any overrun."""
        actual = _amount(actual_cost)
        with self._lock, localcontext() as ctx:
            ctx.prec = 60
            state = self._window()
            holds = dict(state.holds)
            if reservation not in holds:
                raise ValueError("Unknown or already settled reservation")
            del holds[reservation]
            updated = _Ledger(
                start=state.start,
                spent=state.spent + actual,
                holds=tuple(holds.items()),
            )
            object.__setattr__(self, "ledger", updated)

    def release(self, reservation: UUID) -> None:
        """Cancel an unused reservation."""
        self.commit(reservation, 0)
