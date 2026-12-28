"""Pop runtime enums."""

from enum import Enum, Flag, auto


class PoPKind(str, Enum):
    """Supported proof-of-possession scheme identifiers."""

    WIMSE = "wimse"
    JWT_DPoP = "jwtpop"
    CWT = "cwtpop"
    X509 = "x509pop"


class BindType(str, Enum):
    """Confirmation thumbprint binding type."""

    JKT = "jkt"
    X5T_S256 = "x5t#S256"
    COSE_THUMB = "cose_thumb"


class Feature(Flag):
    """Feature flags advertised by a verifier implementation."""

    NONE = 0
    NONCE = auto()
    REPLAY = auto()
    ATH = auto()
    MTLS = auto()
