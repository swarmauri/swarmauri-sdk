"""Private SDK encoding for paired X25519 and ML-KEM-768 keys."""

import base64
import json

from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

_KTY = "X25519+ML-KEM-768"


def _encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _serialize(
    x: X25519PrivateKey, kem: MLKEM768PrivateKey
) -> tuple[bytes, bytes]:
    public = {
        "kty": _KTY,
        "x25519": {
            "kty": "OKP",
            "crv": "X25519",
            "x": _encode(x.public_key().public_bytes_raw()),
        },
        "mlkem768": {"pub": _encode(kem.public_key().public_bytes_raw())},
    }
    private = {
        "kty": _KTY,
        "x25519": {"secret": _encode(x.private_bytes_raw())},
        "mlkem768": {"secret": _encode(kem.private_bytes_raw())},
    }
    return json.dumps(public).encode(), json.dumps(private).encode()


def generate_hybrid() -> tuple[bytes, bytes]:
    """Return public JSON and private JSON containing only seeds."""
    return _serialize(
        X25519PrivateKey.generate(), MLKEM768PrivateKey.generate()
    )


def import_hybrid(
    material: bytes, public: bytes | None
) -> tuple[bytes, bytes]:
    """Reconstruct the public components and reject unrelated keys."""
    try:
        data = json.loads(material)
        if data["kty"] != _KTY:
            raise ValueError("Unexpected hybrid key type")

        def seed(name: str) -> bytes:
            return base64.b64decode(
                data[name]["secret"] + "=" * (-len(data[name]["secret"]) % 4),
                altchars=b"-_",
                validate=True,
            )

        pair = _serialize(
            X25519PrivateKey.from_private_bytes(seed("x25519")),
            MLKEM768PrivateKey.from_seed_bytes(seed("mlkem768")),
        )
        if public is not None and json.loads(public) != json.loads(pair[0]):
            raise ValueError("Mismatched hybrid public key")
        return pair
    except (KeyError, TypeError) as exc:
        raise ValueError("Invalid hybrid key structure") from exc
