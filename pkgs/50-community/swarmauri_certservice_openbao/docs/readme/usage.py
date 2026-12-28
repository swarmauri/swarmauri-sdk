"""Offline transport fixture. Replace the mock with an enrollment client."""

import asyncio
from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_openbao import OpenBaoCertService

fixture = ec.generate_private_key(ec.SECP256R1())
public = fixture.public_key().public_bytes(
    serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
)
key = KeyRef(
    "media", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE, public=public
)
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(fixture, hashes.SHA256())
)
client = Mock(spec=IHttpClient)
reply = client.arequest.return_value = Mock(status_code=200)
reply.json.return_value = {
    "data": {"csr": csr.public_bytes(serialization.Encoding.PEM).decode()}
}
service = OpenBaoCertService(
    client=client, vault="https://bao.example", name="media", version_number=1
)
result = asyncio.run(service.create_csr(key, {}, output_der=True))
assert result == csr.public_bytes(serialization.Encoding.DER)
print("Pinned CSR verified")
