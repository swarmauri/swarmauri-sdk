import re
from typing import Literal

from pydantic import BaseModel
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult

_PATTERNS = (
    re.compile(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}"),
    re.compile(r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)"),
    re.compile(
        r"(?<!\d)(?:\+?1[-. ]?)?\(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}(?!\d)"
    ),
)


def _blocked(value):
    if isinstance(value, BaseModel):
        value = value.model_dump()
    if isinstance(value, dict):
        return any(_blocked(k) or _blocked(v) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return any(_blocked(v) for v in value)
    if value is None or isinstance(value, bool):
        return False
    if not isinstance(value, (str, int, float)):
        return True
    return any(pattern.search(str(value)) for pattern in _PATTERNS)


@ComponentBase.register_type(GuardrailBase, "PIIGuardrail")
class PIIGuardrail(GuardrailBase):
    """Check text for common personal data patterns."""

    type: Literal["PIIGuardrail"] = "PIIGuardrail"

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        if context.input is None and context.output is None:
            return GuardrailResult(False, "Missing content")
        if _blocked(context.input) or _blocked(context.output):
            return GuardrailResult(
                False, "Personal data pattern or unsupported input"
            )
        return GuardrailResult(True)
