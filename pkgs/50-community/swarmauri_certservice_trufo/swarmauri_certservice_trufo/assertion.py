"""Adapt a versioned SDK DER signer to Trufo compact assertions."""

from base64 import urlsafe_b64encode
from json import dumps

from cryptography.hazmat.primitives.asymmetric.utils import (
    decode_dss_signature,
)
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.signing import ISigning


def _encode(data: bytes) -> bytes:
    return urlsafe_b64encode(data).rstrip(b"=")


def instance_assertion(signer: ISigning, key: ICryptoKeyRef):
    """Return a Trufo assertion callback for a protected ES256 instance key."""
    if (
        key.key_type != KeyType.EC
        or KeyUse.SIGN not in key.uses
        or key.material is not None
        or key.export_policy != ExportPolicy.NONE
        or type(key.version) is not int
        or key.version < 1
    ):
        raise ValueError("Expected a non-exportable pinned EC signing key")

    async def sign(claims: dict) -> str:
        header = _encode(b'{"alg":"ES256","typ":"JWT"}')
        payload = _encode(dumps(claims, separators=(",", ":")).encode())
        message = header + b"." + payload
        (sig,) = await signer.sign_bytes(key, message, alg="ES256")
        if (sig.kid, sig.version, sig.format, sig.mode, sig.alg) != (
            key.kid,
            key.version,
            "DER",
            "detached",
            "ES256",
        ):
            raise ValueError("Unexpected assertion signature metadata")
        r, s = decode_dss_signature(sig.artifact)
        raw = r.to_bytes(32, "big") + s.to_bytes(32, "big")
        return (message + b"." + _encode(raw)).decode("ascii")

    return sign
