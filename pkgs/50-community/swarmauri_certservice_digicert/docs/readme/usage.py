"""Offline example with a disposable subscriber key."""

import asyncio
from unittest.mock import Mock
from contextlib import asynccontextmanager
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_digicert import DigiCertCertService

key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
    .public_bytes(serialization.Encoding.DER)
)
client = Mock(spec=IHttpClient)
service = DigiCertCertService(client=client, label="IOT_example")


@asynccontextmanager
async def pending(*args, **kwargs):
    yield Mock(status_code=202, headers={"Retry-After": "60"})


client.astream = pending
print(asyncio.run(service.submit_csr(csr)).retry_after)
