from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_core.authenticators.IAuthenticator import IAuthenticator

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class AuthenticatorBase(ComponentBase, IAuthenticator):
    model_config = ConfigDict(extra="forbid")
    resource: Literal["Authenticator"] = ResourceTypes.AUTHENTICATOR.value
    type: Literal["AuthenticatorBase"] = "AuthenticatorBase"
    _client: object = PrivateAttr(default=None)

    def __init__(self, *, client=None, **data):
        super().__init__(**data)
        self._client = client

    @property
    def client(self):
        if self._client is None:
            raise RuntimeError("trusted client required")
        return self._client
