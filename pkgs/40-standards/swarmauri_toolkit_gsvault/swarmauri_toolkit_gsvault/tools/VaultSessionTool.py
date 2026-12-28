from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultSessionTool(ScopedTool):
    action = "session"
    type: Literal["VaultSessionTool"] = "VaultSessionTool"
    name: Literal["vault_session"] = "vault_session"
    description: str = "Request session for the host-selected target."
