"""Offline example with a disposable subscriber key."""

import asyncio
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
client.arequest.return_value = Mock(status_code=200)
client.arequest.return_value.json.return_value = {
    "ref": "co-example",
    "order_status": "validation required",
}
print(asyncio.run(service.submit_csr(csr)).order_id)
