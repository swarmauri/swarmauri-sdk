"""Key providers runtime enums."""

from enum import Enum


class KeyClass(str, Enum):
    """Key classification."""

    symmetric = "sym"
    asymmetric = "asym"
    opaque = "opaque"


class KeyAlg(str, Enum):
    """Supported key algorithms."""

    CHACHA20_POLY1305 = "CHACHA20_POLY1305"
    AES256_GCM = "AES256_GCM"
    ED25519 = "ED25519"
    MLKEM512 = "ML-KEM-512"
    MLKEM768 = "ML-KEM-768"
    MLKEM1024 = "ML-KEM-1024"
    X25519MLKEM768 = "X25519MLKEM768"
    X25519 = "X25519"
    HMAC_SHA256 = "HMAC_SHA256"
    RSA_OAEP_SHA256 = "RSA_OAEP_SHA256"
    RSA_PSS_SHA256 = "RSA_PSS_SHA256"
    ECDSA_P256_SHA256 = "ECDSA_P256_SHA256"
