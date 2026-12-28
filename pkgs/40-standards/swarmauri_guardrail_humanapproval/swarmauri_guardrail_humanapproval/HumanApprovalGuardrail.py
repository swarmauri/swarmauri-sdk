from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "HumanApprovalGuardrail")
class HumanApprovalGuardrail(GuardrailBase):
    """Require explicit approval for a pending operation."""

    type: Literal["HumanApprovalGuardrail"] = "HumanApprovalGuardrail"

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        if context.metadata.get("human_approved") is not True:
            return GuardrailResult(False, "Human approval required")
        return GuardrailResult(True)
