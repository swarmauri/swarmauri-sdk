"""Describe an action and the check that resolves it."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.evaluator_results import IFinding
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class FindingBase(IFinding, ComponentBase):
    """Describe an action and the check that resolves it."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["FindingBase"] = "FindingBase"
    resource: Literal["Finding"] = ResourceTypes.FINDING.value
    key: str
    category: str
    severity: Literal["blocker", "verify", "advisory"]
    action: str
    recheck: str
    item: str = ""

    def __init__(self, *args, **data):
        bind_fields(IFinding, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "key": self.key,
            "category": self.category,
            "severity": self.severity,
            "action": self.action,
            "recheck": self.recheck,
            "item": self.item,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IFinding, self
        ) == identity(IFinding, other)

    def __hash__(self):
        return hash(identity(IFinding, self))
