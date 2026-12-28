from swarmauri_provenance_solid import SolidProvenance

import asyncio
import httpx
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
provider = SolidProvenance()
claims = {"issuer": "Example"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

manifest = asyncio.run(provider.create(artifact, claims))
signed = asyncio.run(provider.sign(artifact, manifest, key))


# Simulate a Solid server locally. Supply an authenticated client in use.
resources = {}


def handle(request):
    if request.method == "PUT":
        resources[request.url] = request.content
        return httpx.Response(201)
    return httpx.Response(200, content=resources[request.url])


async def round_trip():
    container = "https://pod.example/evidence/"
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(handle)
    ) as client:
        digest = await provider.publish(client, container, signed)
        evidence = await provider.fetch(client, container, digest)
    return await provider.verify(artifact, evidence=evidence, policy=policy)


result = asyncio.run(round_trip())
assert result.trusted
print(result.status.value)
