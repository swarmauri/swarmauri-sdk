from typing import Any, Literal

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from pydantic import Field, PrivateAttr
from referencing import Registry
from referencing.exceptions import Unresolvable
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "SchemaGuardrail")
class SchemaGuardrail(GuardrailBase):
    """Check payloads against JSON Schema Draft 2020-12."""

    type: Literal["SchemaGuardrail"] = "SchemaGuardrail"

    json_schema: dict[str, Any] = Field(frozen=True)
    target: Literal["input", "output"] = "input"
    _validator: Draft202012Validator = PrivateAttr()

    def model_post_init(self, context: object) -> None:
        super().model_post_init(context)
        try:
            Draft202012Validator.check_schema(self.json_schema)
        except SchemaError as exc:
            raise ValueError("Invalid JSON Schema") from exc
        self._validator = Draft202012Validator(
            self.json_schema, registry=Registry()
        )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        value = context.input if self.target == "input" else context.output
        try:
            valid = self._validator.is_valid(value)
        except Unresolvable:
            return GuardrailResult(False, "Unresolved schema reference")
        if not valid:
            return GuardrailResult(False, "Schema validation failed")
        return GuardrailResult(True)
