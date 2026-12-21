from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase

from .base import ScopedTool


@ComponentBase.register_model()
class VaultSSHTool(ScopedTool):
    action = "ssh"
    type: Literal["VaultSSHTool"] = "VaultSSHTool"
    name: Literal["vault_ssh"] = "vault_ssh"
    description: str = "Request ssh for the host-selected target."
