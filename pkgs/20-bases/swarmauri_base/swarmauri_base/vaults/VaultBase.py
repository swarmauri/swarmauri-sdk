from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_core.vaults.IVault import IVault

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class VaultBase(ComponentBase, IVault):
    model_config = ConfigDict(extra="forbid")
    resource: Literal["Vault"] = ResourceTypes.VAULT.value
    type: Literal["VaultBase"] = "VaultBase"
    _client: object = PrivateAttr(default=None)

    def __init__(self, *, client=None, **data):
        super().__init__(**data)
        self._client = client

    @property
    def client(self):
        if self._client is None:
            raise RuntimeError("trusted client required")
        return self._client
