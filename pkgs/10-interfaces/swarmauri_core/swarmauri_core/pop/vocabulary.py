"""Structural contracts for pop values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IPoPKindValue: TypeAlias = IEnumValue[
    str, Literal["wimse", "jwtpop", "cwtpop", "x509pop"]
]
IBindTypeValue: TypeAlias = IEnumValue[
    str, Literal["jkt", "x5t#S256", "cose_thumb"]
]
