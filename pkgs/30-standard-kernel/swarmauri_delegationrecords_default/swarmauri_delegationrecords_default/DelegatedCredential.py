"""Default DelegatedCredential component."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.delegation import DelegatedCredentialBase
from .Grant import Grant


@ComponentBase.register_type(DelegatedCredentialBase, "DelegatedCredential")
class DelegatedCredential(DelegatedCredentialBase):
    """Return a credential alongside its server-side authority record."""

    type: Literal["DelegatedCredential"] = "DelegatedCredential"
    grant: Grant
