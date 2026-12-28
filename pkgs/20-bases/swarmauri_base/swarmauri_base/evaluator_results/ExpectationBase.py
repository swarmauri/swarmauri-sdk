"""Describe a criterion and its source of authority."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.evaluator_results import IExpectation
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ExpectationBase(IExpectation, ComponentBase):
    """Describe a criterion and its source of authority."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ExpectationBase"] = "ExpectationBase"
    resource: Literal["Expectation"] = ResourceTypes.EXPECTATION.value
    id: str = Field(...)
    expected: str
    source: str
    required: bool = True
    authority: Literal["explicit", "policy", "suggestion"] = "policy"
    version: str = "1"
    rationale: str = ""

    def __init__(self, *args, **data):
        bind_fields(IExpectation, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "id": self.id,
            "expected": self.expected,
            "source": self.source,
            "required": self.required,
            "authority": self.authority,
            "version": self.version,
            "rationale": self.rationale,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IExpectation, self
        ) == identity(IExpectation, other)

    def __hash__(self):
        return hash(identity(IExpectation, self))

    @property
    def mandatory(self) -> bool:
        return self.required and self.authority != "suggestion"
