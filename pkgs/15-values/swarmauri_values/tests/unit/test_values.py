"""Verify domain boundaries independently of component discovery."""

import importlib
import subprocess
import sys

import pytest
from pydantic import ValidationError
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_core.provenance.types import IArtifact
from swarmauri_values.crypto import CryptoKeyRef, ExportPolicy, KeyType, KeyUse
from swarmauri_values.guardrails import ToolGuardrailContext
from swarmauri_values.provenance import Artifact, SignedArtifact
from swarmauri_values.signing import Signature


@pytest.mark.unit
def test_key_projection():
    key = CryptoKeyRef(
        "test",
        1,
        KeyType.EC,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=b"synthetic",
        uri="private",
        tags={"label": "internal"},
    )
    assert isinstance(key, ICryptoKeyRef)
    assert set(key.public_payload()) == {
        "kid",
        "version",
        "type",
        "uses",
        "export_policy",
        "public",
    }
    assert key.to_payload()["material"] == b"synthetic"
    assert "synthetic" not in repr(key)
    assert CryptoKeyRef(**key.to_payload()) == key


@pytest.mark.unit
def test_payload_round_trip():
    item = Artifact(b"\x89PNG\xff", "image/png", "example.png")
    assert isinstance(item, IArtifact)
    signed = SignedArtifact(item, b"\xffevidence")
    assert signed.to_payload()["evidence"] == b"\xffevidence"
    assert item.model_dump()["content"] == b"\x89PNG\xff"
    with pytest.raises(ValidationError):
        item.revised(content={"base64": "???"})
    assert (
        SignedArtifact.model_validate_json(signed.model_dump_json()) == signed
    )
    assert item.revised(content=b"changed").content != item.content
    with pytest.raises(ValidationError):
        item.revised(content=42)
    with pytest.raises(TypeError):
        Artifact(b"a", content=b"b", media_type="image/png", name="sample")


@pytest.mark.unit
def test_signature_mapping_and_guard_context():
    sig = Signature("k", 1, "raw", "detached", "ES256", b"data", sig=b"sig")
    assert sig["artifact"] == b"data"
    assert sig.revised(sig=b"new").sig == b"new"
    ctx = ToolGuardrailContext(
        "tool.execute", tool_name="sign", metadata={"tool_name": "wrong"}
    )
    assert ctx.metadata["tool_name"] == "sign"


@pytest.mark.unit
def test_independent_imports():
    for domain in (
        "certs",
        "crypto",
        "guardrails",
        "key_providers",
        "provenance",
        "signing",
    ):
        mod = importlib.import_module(f"swarmauri_values.{domain}")
        for name in mod.__all__:
            assert getattr(mod, name).__module__.startswith(
                "swarmauri_values."
            )
    subprocess.run(
        [
            sys.executable,
            "-c",
            """
import sys
from swarmauri_values import certs, crypto, guardrails
from swarmauri_values import key_providers, provenance, signing
assert "swarmauri_base" not in sys.modules
assert "swarmauri_standard" not in sys.modules
""",
        ],
        check=True,
    )
