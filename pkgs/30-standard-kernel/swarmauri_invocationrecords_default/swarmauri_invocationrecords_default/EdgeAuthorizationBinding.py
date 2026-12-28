"""Configure an edge's caller, target and permission ceiling."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import EdgeAuthorizationBindingBase
from swarmauri_permission_default import Permission


@ComponentBase.register_type(
    EdgeAuthorizationBindingBase, "EdgeAuthorizationBinding"
)
class EdgeAuthorizationBinding(EdgeAuthorizationBindingBase):
    """Configure an edge's caller, target and permission ceiling."""

    type: Literal["EdgeAuthorizationBinding"] = "EdgeAuthorizationBinding"
    permissions: tuple[Permission, ...]
