from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultStatusTool(ScopedTool):
    action = "status"
    type: Literal["VaultStatusTool"] = "VaultStatusTool"
    name: Literal["vault_status"] = "vault_status"
    description: str = "Request status for the host-selected target."
