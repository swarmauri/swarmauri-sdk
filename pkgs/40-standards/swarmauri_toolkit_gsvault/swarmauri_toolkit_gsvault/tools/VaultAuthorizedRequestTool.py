from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultAuthorizedRequestTool(ScopedTool):
    action = "authorized_request"
    type: Literal["VaultAuthorizedRequestTool"] = "VaultAuthorizedRequestTool"
    name: Literal["vault_authorized_request"] = "vault_authorized_request"
    description: str = (
        "Request authorized request for the host-selected target."
    )
