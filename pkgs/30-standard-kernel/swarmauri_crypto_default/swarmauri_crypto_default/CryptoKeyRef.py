"""Identify a key version with optional public or software key data."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import CryptoKeyRefBase


@ComponentBase.register_type(CryptoKeyRefBase, "CryptoKeyRef")
class CryptoKeyRef(CryptoKeyRefBase):
    """Identify a key version with optional public or software key data."""

    type: Literal["CryptoKeyRef"] = "CryptoKeyRef"
