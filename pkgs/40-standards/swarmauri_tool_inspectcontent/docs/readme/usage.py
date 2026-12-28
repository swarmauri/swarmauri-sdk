from swarmauri_tool_inspectcontent import InspectContentTool
from swarmauri_provenance_jws import JwsProvenance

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
provider = JwsProvenance()
claims = {"issuer": "Example"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

manifest = asyncio.run(provider.create(artifact, claims))
signed = asyncio.run(provider.sign(artifact, manifest, key))

tool = InspectContentTool(
    provider=provider, artifact=artifact, evidence=signed.evidence
)
result = tool()
assert result["status"] == "unverified"
assert result["manifest"]["metadata"] == claims
print(result["status"])
