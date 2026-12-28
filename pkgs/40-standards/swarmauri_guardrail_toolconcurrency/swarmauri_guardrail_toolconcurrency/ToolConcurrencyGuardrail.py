from threading import Lock
from typing import Literal

from pydantic import Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase, GuardrailDenied
from swarmauri_base.guardrails.enforcement import tool_cleanup
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ToolConcurrencyGuardrail")
class ToolConcurrencyGuardrail(GuardrailBase):
    """Bound simultaneous tool calls on one shared policy."""

    type: Literal["ToolConcurrencyGuardrail"] = "ToolConcurrencyGuardrail"

    max_concurrent: int = Field(gt=0, strict=True, frozen=True)
    _lock: Lock = PrivateAttr(default_factory=Lock)
    _active: int = PrivateAttr(default=0)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        with self._lock:
            if (
                context.operation == "tool.execute"
                and self._active < self.max_concurrent
            ):
                return GuardrailResult(True)
        return GuardrailResult(False, "No tool slot available")

    def _release(self):
        with self._lock:
            self._active -= 1

    def claim(self, context: IGuardrailContext) -> None:
        cleanup = tool_cleanup()
        with self._lock:
            if cleanup is None or self._active >= self.max_concurrent:
                raise GuardrailDenied(
                    GuardrailResult(False, "Missing tool scope or capacity")
                )
            self._active += 1
            cleanup.callback(self._release)
