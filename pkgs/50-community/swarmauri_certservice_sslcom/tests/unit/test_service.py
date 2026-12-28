from base64 import b64encode
from datetime import datetime, UTC, timedelta
from unittest.mock import Mock
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding
from swarmauri_core.transports import IHttpClient
from swarmauri_core.certs import EnrollmentStatus
from swarmauri_certservice_sslcom import SslComCertService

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


def service(csr, **kwargs):
    return SslComCertService(
        request_der=csr,
        client=Mock(spec=IHttpClient),
        account_key="example",
        secret_key="secret-sws",
        product="configured",
        period=365,
        **kwargs,
    )


def response(**fields):
    reply = Mock(status_code=200)
    reply.json.return_value = fields
    return reply


async def test_order_lifecycle():
    _, leaf, csr = identity("leaf", identity("ca"))
    svc = service(csr, revoke_entire_order="co-abc")
    issued = response(
        order_status="issued",
        certificates=b64encode(leaf.public_bytes(Encoding.DER)).decode(),
    )
    svc.client.arequest.side_effect = [
        response(ref="co-abc", order_status="validation required"),
        issued,
        issued,
        response(status="revoked"),
    ]
    order = await svc.submit_csr(csr)
    assert order.status == EnrollmentStatus.PENDING
    call = svc.client.arequest.await_args
    assert call.args == ("POST", "https://sws-test.sslpki.com/certificates")
    assert call.kwargs["json"]["csr"].startswith(
        "-----BEGIN CERTIFICATE REQUEST-----"
    )
    assert "secret-sws" not in repr(svc) + str(svc.model_dump())
    assert await svc.retrieve_certificate(order.order_id) == (
        leaf.public_bytes(Encoding.DER),
    )
    assert "secret-sws" not in svc.client.arequest.await_args.args[1]
    await svc.revoke_certificate(order.order_id, reason="superseded")
    assert svc.client.arequest.await_args.args[0] == "DELETE"
    assert all(
        not c.kwargs["follow_redirects"]
        for c in svc.client.arequest.await_args_list
    )


async def test_unsafe_calls():
    svc = service(identity("one")[2])
    with pytest.raises(ValueError):
        await svc.get_order("co-../bad")
    with pytest.raises(ValueError):
        await svc.revoke_certificate("co-abc", reason="test")
    with pytest.raises(ValueError):
        await svc.submit_csr(identity("two")[2])
    svc.client.arequest.assert_not_called()


@pytest.mark.parametrize("state", ["issued", "unknown", "pending"])
async def test_unusable_chain(state):
    svc = service(identity("one")[2])
    other = identity("wrong")[1]
    svc.client.arequest.return_value = response(
        order_status=state,
        certificates=b64encode(other.public_bytes(Encoding.DER)).decode(),
    )
    with pytest.raises(ValueError):
        await svc.retrieve_certificate("co-abc")
