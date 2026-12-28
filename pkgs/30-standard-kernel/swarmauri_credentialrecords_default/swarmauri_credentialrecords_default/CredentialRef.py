from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_use.CredentialRefBase import CredentialRefBase


@ComponentBase.register_type(CredentialRefBase, "CredentialRef")
class CredentialRef(CredentialRefBase):
    """Default CredentialRef implementation."""

    type: Literal["CredentialRef"] = "CredentialRef"
