"""Runtime policy controls applied during PoP verification."""

from typing import Literal, Self
from swarmauri_base.pop.enums import BindType
from pydantic import ConfigDict
from swarmauri_core.pop import IPoPVerifyPolicy
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class PoPVerifyPolicyBase(IPoPVerifyPolicy, ComponentBase):
    """Runtime policy controls applied during PoP verification."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["PoPVerifyPolicyBase"] = "PoPVerifyPolicyBase"
    resource: Literal["PoPVerifyPolicy"] = (
        ResourceTypes.POP_VERIFY_POLICY.value
    )
    alg_allow: tuple[str, ...] = ()
    max_skew_s: int = 300
    require_ath: bool = False
    require_bind: BindType | None = None
    htu_exact: bool = False

    def __init__(self, *args, **data):
        bind_fields(IPoPVerifyPolicy, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "alg_allow": self.alg_allow,
            "max_skew_s": self.max_skew_s,
            "require_ath": self.require_ath,
            "require_bind": self.require_bind,
            "htu_exact": self.htu_exact,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IPoPVerifyPolicy, self
        ) == identity(IPoPVerifyPolicy, other)

    def __hash__(self):
        return hash(identity(IPoPVerifyPolicy, self))
