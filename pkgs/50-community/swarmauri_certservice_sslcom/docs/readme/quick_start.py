"""Offline example with a disposable subscriber key."""

from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_sslcom import SslComCertService

key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
    .public_bytes(serialization.Encoding.DER)
)
client = Mock(spec=IHttpClient)
service = SslComCertService(
    client=client,
    request_der=csr,
    account_key="example",
    secret_key="example",
    product="example",
    period=365,
)
print(service.supports())
