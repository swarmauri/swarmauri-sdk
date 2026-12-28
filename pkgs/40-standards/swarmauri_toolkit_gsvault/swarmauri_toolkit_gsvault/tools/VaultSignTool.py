from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultSignTool(ScopedTool):
    action = "sign"
    type: Literal["VaultSignTool"] = "VaultSignTool"
    name: Literal["vault_sign"] = "vault_sign"
    description: str = "Request sign for the host-selected target."
