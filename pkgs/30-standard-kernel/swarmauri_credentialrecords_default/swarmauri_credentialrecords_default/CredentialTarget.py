from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_use.CredentialTargetBase import (
    CredentialTargetBase,
)


@ComponentBase.register_type(CredentialTargetBase, "CredentialTarget")
class CredentialTarget(CredentialTargetBase):
    """Default CredentialTarget implementation."""

    type: Literal["CredentialTarget"] = "CredentialTarget"
