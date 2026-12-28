from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultLogoutTool(ScopedTool):
    action = "logout"
    type: Literal["VaultLogoutTool"] = "VaultLogoutTool"
    name: Literal["vault_logout"] = "vault_logout"
    description: str = "Request logout for the host-selected target."
