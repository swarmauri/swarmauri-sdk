from swarmauri_tool_signcontent import SignContentTool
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

stored = {}


def store(signed):
    stored["demo"] = signed
    return "demo"


tool = SignContentTool(
    provider=provider,
    artifact=artifact,
    claims=claims,
    resolve_key=lambda: key,
    store=store,
)
result = tool()
assert result["status"] == "signed"
assert asyncio.run(
    provider.verify(
        artifact, evidence=stored[result["reference"]].evidence, policy=policy
    )
).trusted
print(result["status"])
