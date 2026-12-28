"""Simulate a pending EST request with an offline transport."""

import asyncio
from contextlib import asynccontextmanager
from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est import EstCertService


@asynccontextmanager
async def pending(*args, **kwargs):
    yield Mock(status_code=202, headers={"Retry-After": "60"})


client = Mock(spec=IHttpClient)
client.astream = pending
service = EstCertService(
    client=client, origin="https://ca.example", label="c2pa-l1"
)
key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
)
order = asyncio.run(
    service.submit_csr(csr.public_bytes(serialization.Encoding.DER))
)
assert order.status == EnrollmentStatus.PENDING
print(order.retry_after)
