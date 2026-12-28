from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_use.CredentialUseResultBase import (
    CredentialUseResultBase,
)


@ComponentBase.register_type(CredentialUseResultBase, "CredentialUseResult")
class CredentialUseResult(CredentialUseResultBase):
    """Default CredentialUseResult implementation."""

    type: Literal["CredentialUseResult"] = "CredentialUseResult"
