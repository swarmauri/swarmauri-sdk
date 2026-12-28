"""Structural contracts for crypto values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IKeyTypeValue: TypeAlias = IEnumValue[
    str,
    Literal[
        "symmetric",
        "rsa",
        "ec",
        "ed25519",
        "x25519",
        "mlkem",
        "x25519-mlkem768",
        "opaque",
    ],
]
IKeyUseValue: TypeAlias = IEnumValue[
    str,
    Literal[
        "encrypt",
        "decrypt",
        "sign",
        "verify",
        "wrap",
        "unwrap",
        "encaps",
        "decaps",
    ],
]
IKeyStateValue: TypeAlias = IEnumValue[
    str, Literal["enabled", "disabled", "destroyed"]
]
IExportPolicyValue: TypeAlias = IEnumValue[
    str, Literal["none", "public_only", "secret_when_allowed"]
]
