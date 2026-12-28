from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultAuthenticateTool(ScopedTool):
    action = "authenticate"
    type: Literal["VaultAuthenticateTool"] = "VaultAuthenticateTool"
    name: Literal["vault_authenticate"] = "vault_authenticate"
    description: str = "Request authenticate for the host-selected target."
