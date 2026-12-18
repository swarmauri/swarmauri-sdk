from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultLoginTool(ScopedTool):
    action = "login"
    type: Literal["VaultLoginTool"] = "VaultLoginTool"
    name: Literal["vault_login"] = "vault_login"
    description: str = "Request login for the host-selected target."
