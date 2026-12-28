"""Carry authenticated ciphertext and key identity."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import AEADCiphertextBase


@ComponentBase.register_type(AEADCiphertextBase, "AEADCiphertext")
class AEADCiphertext(AEADCiphertextBase):
    """Carry authenticated ciphertext and key identity."""

    type: Literal["AEADCiphertext"] = "AEADCiphertext"
