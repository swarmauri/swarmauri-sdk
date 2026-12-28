"""Structural contracts for key providers values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IKeyClassValue: TypeAlias = IEnumValue[str, Literal["sym", "asym", "opaque"]]
IKeyAlgValue: TypeAlias = IEnumValue[
    str,
    Literal[
        "AES256_GCM",
        "ED25519",
        "X25519MLKEM768",
        "X25519",
        "HMAC_SHA256",
        "RSA_OAEP_SHA256",
        "RSA_PSS_SHA256",
        "ECDSA_P256_SHA256",
    ],
]
