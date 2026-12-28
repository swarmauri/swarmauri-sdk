from collections.abc import Mapping
from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ToolArgumentGuardrail")
class ToolArgumentGuardrail(GuardrailBase):
    """Validate tool arguments against exact allowed values."""

    type: Literal["ToolArgumentGuardrail"] = "ToolArgumentGuardrail"

    allowed_values: dict[
        str, tuple[StrictStr | int | float | bool | None, ...]
    ] = Field(min_length=1)
    allow_extra: bool = Field(default=False, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        args = context.input
        if context.operation != "tool.execute" or not isinstance(
            args, Mapping
        ):
            return GuardrailResult(False, "Missing tool arguments")
        if not self.allow_extra and set(args) - self.allowed_values.keys():
            return GuardrailResult(False, "Unexpected argument")
        for key, options in self.allowed_values.items():
            if key not in args or not any(
                type(args[key]) is type(item) and args[key] == item
                for item in options
            ):
                return GuardrailResult(False, "Argument denied")
        return GuardrailResult(True)
