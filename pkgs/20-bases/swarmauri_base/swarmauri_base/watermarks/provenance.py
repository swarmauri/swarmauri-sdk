"""Detached Ed25519 records for losslessly preserved RGB pixels."""

from __future__ import annotations
from typing import TYPE_CHECKING
from hashlib import sha256
import json

if TYPE_CHECKING:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey,
        Ed25519PublicKey,
    )
    from PIL import Image

from ._dwt_dct import DwtDctWatermarkBase


def _manifest(
    codec: DwtDctWatermarkBase, image: Image.Image, payload: bytes, issuer: str
) -> bytes:
    if (
        image.mode != "RGB"
        or not isinstance(issuer, str)
        or not issuer.strip()
        or len(issuer) > 256
    ):
        raise ValueError("Provide RGB pixels and a nonempty issuer")
    codec.validate_payload(payload, codec.payload_bytes)
    record = {
        "schema": "swarmauri.watermark.rgb.v1",
        "issuer": issuer,
        "id": payload.hex(),
        "codec": codec.type,
        "strength": float(codec.strength),
        "adaptive": codec.adaptive,
        "parity_bytes": codec.parity_bytes,
        "size": image.size,
        "rgb_sha256": sha256(image.tobytes()).hexdigest(),
    }
    return json.dumps(record, sort_keys=True, separators=(",", ":")).encode(
        "ascii"
    )


def embed_signed(
    codec: DwtDctWatermarkBase,
    image: Image.Image,
    payload: bytes,
    *,
    issuer: str,
    key: Ed25519PrivateKey,
) -> tuple[Image.Image, bytes]:
    """Return a marked image and detached JSON for storage under the ID."""
    marked = codec.embed(image, payload)
    if codec.extract(marked) != payload:
        raise ValueError("Payload did not survive embedding")
    manifest = _manifest(codec, marked, payload, issuer)
    return marked, json.dumps(
        {
            "manifest": manifest.decode("ascii"),
            "signature": key.sign(manifest).hex(),
        }
    ).encode("ascii")


def verify_signed(
    codec: DwtDctWatermarkBase,
    image: Image.Image,
    sidecar: bytes,
    *,
    issuer: str,
    key: Ed25519PublicKey,
) -> bool:
    """Verify against a trusted issuer/key pair and the extracted asset ID."""
    from cryptography.exceptions import InvalidSignature

    if not isinstance(sidecar, bytes) or len(sidecar) > 16384:
        return False
    try:
        record = json.loads(sidecar)
        if not isinstance(record, dict) or set(record) != {
            "manifest",
            "signature",
        }:
            return False
        if not isinstance(record["manifest"], str):
            return False
        manifest = record["manifest"].encode("ascii")
        key.verify(bytes.fromhex(record["signature"]), manifest)
        payload = codec.extract(image)
        return payload is not None and manifest == _manifest(
            codec, image, payload, issuer
        )
    except (InvalidSignature, TypeError, ValueError, RecursionError):
        return False
