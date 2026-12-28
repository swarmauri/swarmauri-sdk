from collections.abc import Mapping
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "PathGuardrail")
class PathGuardrail(GuardrailBase):
    """Restrict resolved paths to configured local roots."""

    type: Literal["PathGuardrail"] = "PathGuardrail"

    allowed_roots: tuple[Path, ...] = Field(min_length=1, frozen=True)
    argument: str = "path"

    @field_validator("allowed_roots")
    @classmethod
    def roots(cls, roots):
        if not all(p.is_absolute() for p in roots):
            raise ValueError("Roots must be absolute")
        return tuple(p.resolve(strict=True) for p in roots)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        data = context.input
        raw = data.get(self.argument) if isinstance(data, Mapping) else data
        if not isinstance(raw, (str, Path)) or not str(raw).strip():
            return GuardrailResult(False, "Missing path")
        try:
            target = Path(raw).resolve()
            if any(target.is_relative_to(root) for root in self.allowed_roots):
                return GuardrailResult(True)
        except (OSError, ValueError, RuntimeError):
            pass
        return GuardrailResult(False, "Path outside allowed roots")
