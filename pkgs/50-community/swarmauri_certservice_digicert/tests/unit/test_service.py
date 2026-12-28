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
from swarmauri_certservice_digicert import DigiCertCertService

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


def transport(leaf):
    client = Mock(spec=IHttpClient)

    async def chunks():
        yield b64encode(pkcs7.serialize_certificates([leaf], Encoding.DER))

    @asynccontextmanager
    async def stream(method, url, **opts):
        assert not opts["follow_redirects"]
        response = Mock(
            status_code=200, headers={"content-type": "application/pkcs7-mime"}
        )
        response.aiter_bytes = chunks
        yield response

    client.astream.side_effect = stream
    return client


@pytest.mark.parametrize("group", [None, "devices"])
async def test_policy(group):
    _, leaf, csr = identity("leaf", identity("ca"))
    svc = DigiCertCertService(
        client=transport(leaf), label="IOT_abc", device_group=group
    )
    for op, path in [
        (svc.submit_csr, "simpleenroll"),
        (svc.renew_certificate, "simplereenroll"),
    ]:
        assert (await op(csr)).chain == (leaf.public_bytes(Encoding.DER),)
        prefix = "https://devtm.one.digicert.com/.well-known/est/devicetrustmanager/IOT_abc/"
        assert (
            svc.client.astream.call_args.args[1]
            == prefix + ("device-group/devices/" if group else "") + path
        )


@pytest.mark.parametrize(
    "opts",
    [
        {"label": "../foo"},
        {"label": "wrong"},
        {"device_group": "abc/other"},
        {"origin": "https://evil.example"},
    ],
)
async def test_reject_invalid_policy(opts):
    with pytest.raises(ValueError):
        DigiCertCertService(
            client=transport(None), **{"label": "IOT_abc", **opts}
        )


async def test_wrong_key():
    svc = DigiCertCertService(
        client=transport(identity("other")[1]),
        label="IOT_abc",
        origin="https://clientauth.devtm.one.digicert.com",
    )
    with pytest.raises(ValueError):
        await svc.submit_csr(identity("leaf")[2])
