import json
from base64 import urlsafe_b64decode
from datetime import datetime, timezone, timedelta
import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy
from swarmauri_base.provenance.enums import Status
from swarmauri_provenance_vc import VcProvenance


@pytest.mark.unit
@pytest.mark.asyncio
async def test_vc_jose_and_issuer_policy():
    private = Ed25519PrivateKey.generate()
    key = KeyRef(
        "issuer-key",
        1,
        KeyType.ED25519,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=private.private_bytes_raw(),
    )
    policy = VerificationPolicy(
        trusted_keys=(private.public_key().public_bytes_raw(),)
    )
    artifact = Artifact(b"example", "text/plain", "entry")
    issuer = VcProvenance(issuer="https://example.org/issuer")
    manifest = await issuer.create(artifact, {"published": True})
    signed = await issuer.sign(artifact, manifest, key)
    header, payload, signature = signed.evidence.split(b".")
    private.public_key().verify(
        urlsafe_b64decode(signature + b"=="), header + b"." + payload
    )
    assert json.loads(urlsafe_b64decode(header + b"==="))["typ"] == "vc+jwt"
    assert (
        json.loads(urlsafe_b64decode(payload + b"==="))["@context"][0]
        == "https://www.w3.org/ns/credentials/v2"
    )
    now = datetime.now(timezone.utc)
    for changes in [
        {"issuer": "https://wrong.example"},
        {"validUntil": (now - timedelta(hours=1)).isoformat()},
        {"validFrom": (now + timedelta(hours=1)).isoformat()},
        {"credentialStatus": {}},
        {"@context": ["https://other.example"]},
    ]:
        token = jwt.encode(
            manifest.data | changes,
            private,
            algorithm="EdDSA",
            headers={"typ": "vc+jwt", "cty": "vc", "kid": "issuer-key"},
        )
        result = await issuer.verify(
            artifact, evidence=token.encode(), policy=policy
        )
        assert result.status == Status.INVALID
