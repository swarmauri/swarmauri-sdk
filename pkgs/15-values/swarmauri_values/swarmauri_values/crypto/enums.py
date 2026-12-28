"""Crypto runtime enums."""

from enum import Enum


class JWAAlg(str, Enum):
    """Registered JWA algorithm names from RFC 7518."""

    HS256 = "HS256"
    HS384 = "HS384"
    HS512 = "HS512"
    RS256 = "RS256"
    RS384 = "RS384"
    RS512 = "RS512"
    PS256 = "PS256"
    PS384 = "PS384"
    PS512 = "PS512"
    ES256 = "ES256"
    ES384 = "ES384"
    ES512 = "ES512"
    ES256K = "ES256K"
    EDDSA = "EdDSA"
    RSA_OAEP = "RSA-OAEP"
    RSA_OAEP_256 = "RSA-OAEP-256"
    ECDH_ES = "ECDH-ES"
    ECDH_ES_X25519_MLKEM768 = "ECDH-ES+X25519MLKEM768"
    DIR = "dir"
    A128GCM = "A128GCM"
    A192GCM = "A192GCM"
    A256GCM = "A256GCM"


class KeyType(str, Enum):
    SYMMETRIC = "symmetric"
    RSA = "rsa"
    EC = "ec"
    ED25519 = "ed25519"
    X25519 = "x25519"
    MLKEM = "mlkem"
    X25519_MLKEM768 = "x25519-mlkem768"
    OPAQUE = "opaque"  # e.g., HSM handle only / non-extractable materials


class KeyUse(str, Enum):
    ENCRYPT = "encrypt"
    DECRYPT = "decrypt"
    SIGN = "sign"
    VERIFY = "verify"
    WRAP = "wrap"
    UNWRAP = "unwrap"
    ENCAPS = "encaps"
    DECAPS = "decaps"


class KeyState(str, Enum):
    ENABLED = "enabled"
    DISABLED = "disabled"
    DESTROYED = "destroyed"


class ExportPolicy(str, Enum):
    NONE = "none"  # never export
    PUBLIC_ONLY = "public_only"  # export public/verification material
    SECRET_WHEN_ALLOWED = (
        "secret_when_allowed"  # secret export gated by policy
    )
