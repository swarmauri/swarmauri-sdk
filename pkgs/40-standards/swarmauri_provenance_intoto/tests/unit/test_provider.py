from pathlib import Path
from runpy import run_path
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy
from swarmauri_base.provenance.enums import Status
from swarmauri_provenance_intoto import InTotoProvenance

exercise = run_path(
    str(Path(__file__).resolve().parents[5] / "tools/provenance/contract.py")
)["exercise"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_contract():
    sk = Ed25519PrivateKey.generate()
    key = KeyRef(
        "test",
        1,
        KeyType.ED25519,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=sk.private_bytes_raw(),
    )
    pk = sk.public_key().public_bytes_raw()
    provider = InTotoProvenance()
    artifact = Artifact(b"sample", "text/plain", "sample.txt")
    policy = VerificationPolicy(trusted_keys=(pk,))
    wrong = VerificationPolicy(
        trusted_keys=(
            Ed25519PrivateKey.generate().public_key().public_bytes_raw(),
        )
    )
    signed = await exercise(
        provider, artifact, key, policy, wrong, lambda b: b + b"!"
    )
    assert (
        await provider.verify(
            artifact,
            evidence=signed.evidence,
            policy=VerificationPolicy(candidate_keys=(pk,)),
        )
    ).status == Status.VALID_UNTRUSTED
    assert (
        await provider.verify(artifact, evidence=signed.evidence)
    ).status == Status.INDETERMINATE
    for invalid in [b"", b"{}", b'{"a":1,"a":2}', b"null"]:
        assert (
            await provider.verify(artifact, evidence=invalid, policy=policy)
        ).status == Status.INVALID

    # Check the wire format without using the producer's DSSE adapter.
    import json
    from base64 import b64decode

    envelope = json.loads(signed.evidence)
    payload = b64decode(envelope["payload"])
    prefix = b"DSSEv1 28 application/vnd.in-toto+json "
    sk.public_key().verify(
        b64decode(envelope["signatures"][0]["sig"]),
        prefix + str(len(payload)).encode() + b" " + payload,
    )
    assert json.loads(payload)["_type"] == "https://in-toto.io/Statement/v1"
    envelope["payloadType"] = "text/plain"
    assert (
        await provider.verify(
            artifact, evidence=json.dumps(envelope).encode(), policy=policy
        )
    ).status == Status.INVALID
