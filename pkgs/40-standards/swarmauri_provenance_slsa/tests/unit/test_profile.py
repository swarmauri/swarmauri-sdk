import json
from base64 import b64decode
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy
from swarmauri_base.provenance.enums import Status
from swarmauri_provenance_slsa import SlsaProvenance
from swarmauri_provenance_intoto import InTotoProvenance


@pytest.mark.unit
@pytest.mark.asyncio
async def test_build_policy_and_generic_reader():
    private = Ed25519PrivateKey.generate()
    key = KeyRef(
        "builder",
        1,
        KeyType.ED25519,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=private.private_bytes_raw(),
    )
    policy = VerificationPolicy(
        trusted_keys=(private.public_key().public_bytes_raw(),)
    )
    artifact = Artifact(b"release", "application/octet-stream", "dist")
    config = dict(
        build_type="https://build.example/v1",
        builder_id="https://ci.example/build",
    )
    params = {"source": "main", "debug": False}
    provider = SlsaProvenance(**config)
    manifest = await provider.create(artifact, params)
    signed = await provider.sign(artifact, manifest, key)
    statement = json.loads(b64decode(json.loads(signed.evidence)["payload"]))
    assert (
        statement["predicate"]["buildDefinition"]["externalParameters"]
        == params
    )
    reader = InTotoProvenance(predicate_type="https://slsa.dev/provenance/v1")
    assert (
        await reader.verify(artifact, evidence=signed.evidence, policy=policy)
    ).trusted
    for change in [
        {"builder_id": "https://other.example"},
        {"build_type": "https://build.example/v2"},
        {"expected_parameters": {"source": "main", "debug": 0}},
    ]:
        verifier = SlsaProvenance(**(config | change))
        assert (
            await verifier.verify(
                artifact, evidence=signed.evidence, policy=policy
            )
        ).status == Status.INVALID
    incomplete = await reader.sign(
        artifact, await reader.create(artifact, {}), key
    )
    assert (
        await provider.verify(
            artifact, evidence=incomplete.evidence, policy=policy
        )
    ).status == Status.INVALID
