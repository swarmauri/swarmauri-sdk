from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultBrowserLoginTool(ScopedTool):
    action = "browser_login"
    type: Literal["VaultBrowserLoginTool"] = "VaultBrowserLoginTool"
    name: Literal["vault_browser_login"] = "vault_browser_login"
    description: str = "Request browser login for the host-selected target."
