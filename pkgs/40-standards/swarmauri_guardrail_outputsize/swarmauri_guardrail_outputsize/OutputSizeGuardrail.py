import json
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "OutputSizeGuardrail")
class OutputSizeGuardrail(GuardrailBase):
    """Bound response size in bytes."""

    type: Literal["OutputSizeGuardrail"] = "OutputSizeGuardrail"

    max_bytes: int = Field(ge=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        value = context.output
        if value is None:
            return GuardrailResult(False, "Missing output")
        try:
            if not isinstance(value, (str, bytes)):
                value = json.dumps(
                    value,
                    ensure_ascii=False,
                    allow_nan=False,
                    separators=(",", ":"),
                )
            length = len(value if isinstance(value, bytes) else value.encode())
        except (TypeError, ValueError, RecursionError):
            return GuardrailResult(False, "Unmeasurable output")
        if length > self.max_bytes:
            return GuardrailResult(False, "Output exceeds byte limit")
        return GuardrailResult(True)
