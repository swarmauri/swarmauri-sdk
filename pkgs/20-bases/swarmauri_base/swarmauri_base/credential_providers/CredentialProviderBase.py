from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_core.credential_providers.ICredentialProvider import (
    ICredentialProvider,
)

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class CredentialProviderBase(ComponentBase, ICredentialProvider):
    model_config = ConfigDict(extra="forbid")
    resource: Literal["CredentialProvider"] = (
        ResourceTypes.CREDENTIAL_PROVIDER.value
    )
    type: Literal["CredentialProviderBase"] = "CredentialProviderBase"
    _client: object = PrivateAttr(default=None)

    def __init__(self, *, client=None, **data):
        super().__init__(**data)
        self._client = client

    @property
    def client(self):
        if self._client is None:
            raise RuntimeError("trusted client required")
        return self._client
