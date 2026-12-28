from datetime import datetime, UTC, timedelta
from unittest.mock import Mock
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_certservice_trustasia import TrustAsiaCertService
from swarmauri_core.certs import ICertificateEnrollment
from swarmauri_certservice_est.order import CertificateOrder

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


async def test_handoff():
    ca = identity("ca")
    _, leaf, csr = identity("leaf", ca)
    svc = TrustAsiaCertService(request_der=csr)
    assert (
        x509.load_pem_x509_csr(svc.prepare_csr()).public_key()
        == leaf.public_key()
    )
    assert "submit_csr" not in svc.supports()["features"]
    with pytest.raises(NotImplementedError):
        await svc.submit_csr(csr)
    order = svc.import_certificate(
        "ref",
        (ca[1].public_bytes(Encoding.PEM), leaf.public_bytes(Encoding.DER)),
    )
    assert order.chain == (
        leaf.public_bytes(Encoding.DER),
        ca[1].public_bytes(Encoding.DER),
    )


async def test_gateway():
    _, leaf, csr = identity("leaf", identity("ca"))
    gateway = Mock(spec=ICertificateEnrollment)
    gateway.submit_csr.return_value = CertificateOrder(
        "ref", EnrollmentStatus.PENDING
    )
    gateway.get_order.return_value = CertificateOrder(
        "ref", EnrollmentStatus.ISSUED, (leaf.public_bytes(Encoding.DER),)
    )
    svc = TrustAsiaCertService(request_der=csr, gateway=gateway)
    order = await svc.submit_csr(csr)
    assert (
        await svc.retrieve_certificate(order.order_id)
        == gateway.get_order.return_value.chain
    )
    with pytest.raises(ValueError):
        await svc.get_order("other")
    with pytest.raises(ValueError):
        await svc.submit_csr(identity("other")[2])


async def test_mismatch():
    svc = TrustAsiaCertService(request_der=identity("one")[2])
    with pytest.raises(ValueError):
        svc.import_certificate(
            "ref", (identity("two")[1].public_bytes(Encoding.DER),)
        )
    with pytest.raises(ValueError):
        TrustAsiaCertService(request_der=b"malformed").prepare_csr()
