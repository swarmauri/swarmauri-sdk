from swarmauri_provenance_slsa import SlsaProvenance

import asyncio
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy

private = Ed25519PrivateKey.generate()
key = KeyRef(
    "demo",
    1,
    KeyType.ED25519,
    (KeyUse.SIGN,),
    ExportPolicy.NONE,
    material=private.private_bytes_raw(),
)
artifact = Artifact(b"example", "text/plain", "example.txt")
provider = SlsaProvenance(
    build_type="https://build.example/v1",
    builder_id="https://ci.example/worker",
)
claims = {"source": "https://example.org/src", "ref": "refs/tags/v1"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

manifest = asyncio.run(provider.create(artifact, claims))
signed = asyncio.run(provider.sign(artifact, manifest, key))

result = asyncio.run(
    provider.verify(artifact, evidence=signed.evidence, policy=policy)
)
assert result.trusted
print(result.status.value)
