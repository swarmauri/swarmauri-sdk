"""Check the fail-closed result when no status evidence is supplied."""

import asyncio
from cryptography.hazmat.primitives import serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_certs_c2pa import C2paCertService

key = ec.generate_private_key(ec.SECP256R1()).public_key()
service = C2paCertService(
    product="Example",
    organization="Example Org",
    country="US",
    record_id="c92fe8f7-f828-45f4-9420-f068c5186692",
    public_key_der=key.public_bytes(
        ser.Encoding.DER, ser.PublicFormat.SubjectPublicKeyInfo
    ),
)
result = asyncio.run(service.verify_cert(b""))
assert not result["valid"]
print(result["reason"])
