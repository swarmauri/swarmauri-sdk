"""Structural contracts for mre crypto values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IMreModeValue: TypeAlias = IEnumValue[
    str, Literal["enc_once_headers", "sealed_per_recipient", "sealed_cek_aead"]
]
