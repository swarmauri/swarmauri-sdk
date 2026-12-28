"""Default Grant component."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.delegation import GrantBase
from swarmauri_permission_default import Permission


@ComponentBase.register_type(GrantBase, "Grant")
class Grant(GrantBase):
    """Authorize a holder within a task and optional parent grant."""

    type: Literal["Grant"] = "Grant"
    permissions: tuple[Permission, ...]
