"""Confirmation binding requirement expressed by the access token."""

from typing import Literal, Self
from swarmauri_base.pop.enums import BindType
from pydantic import ConfigDict
from swarmauri_core.pop import ICnfBinding
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class CnfBindingBase(ICnfBinding, ComponentBase):
    """Confirmation binding requirement expressed by the access token."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CnfBindingBase"] = "CnfBindingBase"
    resource: Literal["CnfBinding"] = ResourceTypes.CNF_BINDING.value
    bind_type: BindType
    value_b64u: str

    def __init__(self, *args, **data):
        bind_fields(ICnfBinding, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "bind_type": self.bind_type,
            "value_b64u": self.value_b64u,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICnfBinding, self
        ) == identity(ICnfBinding, other)

    def __hash__(self):
        return hash(identity(ICnfBinding, self))
