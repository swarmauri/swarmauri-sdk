from pathlib import Path
from runpy import run_path
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy
from swarmauri_base.provenance.enums import Status
from swarmauri_provenance_jws import JwsProvenance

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
    provider = JwsProvenance()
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

    from swarmauri_tool_signimage import verify_image_signature

    assert await verify_image_signature(
        artifact.content,
        signed.evidence,
        algorithm="EdDSA",
        verify_options={"ed_pubkeys": [pk]},
    )
