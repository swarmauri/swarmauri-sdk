import asyncio
import base64
import hashlib
import json

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_tool_verifyimage import VerifyImageTool


def encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=")


@pytest.fixture
def bundle():
    key = Ed25519PrivateKey.generate()
    image = b"example"
    manifest = {
        "artifact_id": "demo",
        "sha256": hashlib.sha256(image).hexdigest(),
        "schema_version": 1,
        "byte_count": len(image),
        "metadata": {"issuer": "demo"},
    }
    payload = json.dumps(manifest, sort_keys=True, separators=(",", ":"))
    msg = encode(b'{"alg":"EdDSA"}') + b"." + encode(payload.encode())
    token = msg + b"." + encode(key.sign(msg))
    return dict(
        image=image,
        signature_file=json.dumps(
            {"manifest": manifest, "jws": token.decode()}
        ).encode(),
        public_key=key.public_key().public_bytes_raw(),
    )


@pytest.mark.unit
def test_verify(bundle):
    tool = VerifyImageTool(**bundle)
    result = tool()
    assert result == asyncio.run(tool.averify())
    assert result == dict(
        status="verified",
        artifact_id="demo",
        sha256=hashlib.sha256(bundle["image"]).hexdigest(),
        key_sha256=hashlib.sha256(bundle["public_key"]).hexdigest(),
    )
    assert not set(bundle).intersection(tool.model_dump())


@pytest.mark.unit
@pytest.mark.parametrize(
    "change", ["image", "key", "metadata", "signature", "malformed", "null"]
)
def test_rejection(bundle, change):
    record = json.loads(bundle["signature_file"])
    if change == "image":
        bundle["image"] = b"Example"
    elif change == "key":
        bundle["public_key"] = (
            Ed25519PrivateKey.generate().public_key().public_bytes_raw()
        )
    elif change == "metadata":
        record["manifest"]["metadata"]["issuer"] = "other"
    elif change == "signature":
        record["jws"] = (
            record["jws"].rsplit(".", 1)[0] + "." + encode(bytes(64)).decode()
        )
    elif change == "null":
        record = None
    bundle["signature_file"] = (
        b"{" if change == "malformed" else json.dumps(record).encode()
    )
    assert VerifyImageTool(**bundle)() == {"status": "invalid"}


@pytest.mark.unit
def test_backend_failure_is_not_an_invalid_signature(bundle, monkeypatch):
    from importlib import import_module

    async def unavailable(*args, **kwargs):
        raise ValueError("backend is unavailable")

    module = import_module("swarmauri_tool_verifyimage.VerifyImageTool")
    monkeypatch.setattr(module, "verify_image_signature", unavailable)
    assert VerifyImageTool(**bundle)() == {"status": "verification_error"}
