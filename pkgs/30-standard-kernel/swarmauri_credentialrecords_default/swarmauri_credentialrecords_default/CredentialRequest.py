from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_use.CredentialRequestBase import (
    CredentialRequestBase,
)


@ComponentBase.register_type(CredentialRequestBase, "CredentialRequest")
class CredentialRequest(CredentialRequestBase):
    """Default CredentialRequest implementation."""

    type: Literal["CredentialRequest"] = "CredentialRequest"
