from base64 import b64encode
from contextlib import asynccontextmanager
from datetime import datetime, UTC, timedelta
from unittest.mock import Mock
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding, pkcs7
from swarmauri_core.transports import IHttpClient
from swarmauri_core.certs import EnrollmentStatus
from swarmauri_certservice_est import EstCertService

pytestmark = [pytest.mark.unit, pytest.mark.asyncio]


def identity(label, parent=None):
    priv = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME, label)])
    now = datetime.now(UTC)
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(parent[1].subject if parent else name)
        .public_key(priv.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(days=1))
        .not_valid_after(now + timedelta(days=1))
        .add_extension(x509.BasicConstraints(parent is None, None), True)
        .sign(parent[0] if parent else priv, hashes.SHA256())
    )
    csr = (
        x509.CertificateSigningRequestBuilder()
        .subject_name(name)
        .sign(priv, hashes.SHA256())
    )
    return priv, cert, csr.public_bytes(Encoding.DER)


def service(
    status,
    data=b"",
    retry="30",
    mime="application/pkcs7-mime; smime-type=certs-only",
):
    client = Mock(spec=IHttpClient)

    async def chunks():
        yield data[:8]
        yield data[8:]

    @asynccontextmanager
    async def stream(method, url, **kwargs):
        assert not kwargs["follow_redirects"]
        assert url.startswith("https://ca.test/.well-known/est/l1/")
        reply = Mock(
            status_code=status,
            headers={"Content-Type": mime, "Retry-After": retry},
        )
        reply.aiter_bytes = chunks
        yield reply

    client.astream.side_effect = stream
    return EstCertService(client=client, origin="https://ca.test", label="l1")


async def test_enroll_and_renew():
    ca = identity("ca")
    _, leaf, req = identity("leaf", ca)
    client = service(
        200,
        b64encode(pkcs7.serialize_certificates([ca[1], leaf], Encoding.DER)),
    )
    first = await client.submit_csr(req)
    assert first.chain == (
        leaf.public_bytes(Encoding.DER),
        ca[1].public_bytes(Encoding.DER),
    )
    assert first.status == EnrollmentStatus.ISSUED
    call = client.client.astream.call_args
    assert call.args[1].endswith("/simpleenroll")
    assert call.kwargs["body"] == b64encode(req)
    assert call.kwargs["headers"]["Content-Type"] == "application/pkcs10"
    assert (await client.renew_certificate(req)).order_id != first.order_id
    assert client.client.astream.call_args.args[1].endswith("/simplereenroll")
    with pytest.raises(ValueError):
        await client.submit_csr(identity("other")[2])
    with pytest.raises(ValueError):
        await client.cacerts()
    ca_only = service(
        200, b64encode(pkcs7.serialize_certificates([ca[1]], Encoding.DER))
    )
    assert await ca_only.cacerts() == first.chain[1:]


async def test_states_and_no_auto_replay():
    csr = identity("request")[2]
    est = service(202)
    order = await est.submit_csr(csr)
    assert order.retry_after == 30 and order.status == EnrollmentStatus.PENDING
    est.client.astream.assert_called_once()
    assert (
        await service(403).submit_csr(csr)
    ).status == EnrollmentStatus.DENIED
    with pytest.raises(NotImplementedError):
        await est.revoke_certificate(order.order_id, reason="test")


@pytest.mark.parametrize(
    "status,body,retry,mime",
    [
        (202, b"", "", ""),
        (302, b"", "", ""),
        (500, b"", "", ""),
        (200, b"?!", "", "application/pkcs7-mime"),
        (200, b"", "", "text/html"),
        (200, b"x" * 1048577, "", "application/pkcs7-mime"),
    ],
)
async def test_bad_responses(status, body, retry, mime):
    with pytest.raises(ValueError):
        await service(status, body, retry, mime).submit_csr(
            identity("request")[2]
        )


async def test_bad_signature():
    csr = identity("request")[2]
    est = service(200)
    with pytest.raises(ValueError):
        await est.submit_csr(csr[:-1] + bytes([csr[-1] ^ 1]))
    est.client.astream.assert_not_called()
