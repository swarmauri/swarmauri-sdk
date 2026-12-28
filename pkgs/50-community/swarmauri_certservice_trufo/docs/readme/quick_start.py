"""Offline example with a disposable subscriber key."""

from unittest.mock import Mock, AsyncMock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_trufo import TrufoCertService

key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
    .public_bytes(serialization.Encoding.DER)
)
client = Mock(spec=IHttpClient)
service = TrufoCertService(
    client=client,
    ra_client=Mock(spec=IHttpClient),
    instance_id="gpi_example",
    credential_id="gpic_example",
    sign_assertion=AsyncMock(return_value="demo.signed.assertion"),
)
print(service.supports())
