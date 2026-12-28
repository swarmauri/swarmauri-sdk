"""Default Permission component."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.permissions import PermissionBase


@ComponentBase.register_type(PermissionBase, "Permission")
class Permission(PermissionBase):
    """Allow one exact action on one exact resource within a tenant."""

    type: Literal["Permission"] = "Permission"
