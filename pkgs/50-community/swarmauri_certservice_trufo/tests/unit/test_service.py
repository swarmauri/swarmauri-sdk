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
from swarmauri_certservice_trufo import TrufoCertService
from unittest.mock import AsyncMock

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


def service(leaf, **extra):
    ra = Mock(spec=IHttpClient)
    ra.arequest.return_value = Mock(status_code=200)
    ra.arequest.return_value.json.return_value = {"csr_jwt": "one.use.token"}
    return TrufoCertService(
        client=transport(leaf),
        ra_client=ra,
        instance_id="gpi_test",
        credential_id="gpic_test",
        sign_assertion=AsyncMock(return_value="a.b.c"),
        **extra,
    )


async def test_exchange_and_rekey():
    ca = identity("ca")
    _, leaf, csr = identity("new", ca)
    _, old, oldcsr = identity("old", ca)
    svc = service(leaf, previous_leaf_der=old.public_bytes(Encoding.DER))
    with pytest.raises(ValueError, match="Rekey"):
        await svc.renew_certificate(oldcsr)
    svc.ra_client.arequest.assert_not_called()
    for op in (svc.submit_csr, svc.renew_certificate):
        result = await op(csr)
        assert result.chain == (leaf.public_bytes(Encoding.DER),)
    assert svc.ra_client.arequest.await_count == 2
    claims = svc.sign_assertion.await_args.args[0]
    assert claims["aud"] == "trufo-ra" and claims["exp"] - claims["iat"] == 60
    call = svc.ra_client.arequest.await_args
    assert call.args[1] == "https://test.api.trufo.ai/ra/c2pa/csr-jwt"
    assert call.kwargs["json"] == {
        "client_assertion": "a.b.c",
        "leaf_type": "c2pa-l1",
    }
    assert not call.kwargs["follow_redirects"]
    est = svc.client.astream.call_args
    assert (
        est.args[1]
        == "https://test.ca.trufo.ai/.well-known/est/c2pa-l1/simpleenroll"
    )
    assert (
        est.kwargs["headers"]["Authorization"]
        == "Basic " + b64encode(b":one.use.token").decode()
    )
    assert "one.use.token" not in repr(svc)


@pytest.mark.parametrize(
    "extra",
    [
        {"origin": "https://malicious.test"},
        {"label": "c2pa-l2"},
        {"ra_origin": "https://api.trufo.ai"},
    ],
)
async def test_environment(extra):
    with pytest.raises(ValueError):
        service(None, **extra)


@pytest.mark.parametrize("status", [200, 403])
async def test_invalid_authorization(status):
    svc = service(None)
    reply = svc.ra_client.arequest.return_value
    reply.status_code = status
    reply.json.return_value = {"csr_jwt": "bad"}
    with pytest.raises(ValueError):
        await svc.submit_csr(identity("test")[2])
    svc.client.astream.assert_not_called()


async def test_instance_jws():
    import json
    from base64 import urlsafe_b64decode
    from cryptography.hazmat.primitives.asymmetric.utils import (
        encode_dss_signature,
    )
    from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
    from swarmauri_base.crypto.enums import (
        ExportPolicy,
        KeyType,
        KeyUse,
    )
    from swarmauri_core.signing import ISigning
    from swarmauri_standard.records.signing import Signature
    from swarmauri_certservice_trufo import instance_assertion

    key = KeyRef("instance", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)
    priv = ec.generate_private_key(ec.SECP256R1())
    signer = Mock(spec=ISigning)

    async def sign(ref, payload, *, alg):
        assert ref == key and alg == "ES256"
        der = priv.sign(payload, ec.ECDSA(hashes.SHA256()))
        return [Signature("instance", 1, "DER", "detached", alg, der)]

    signer.sign_bytes.side_effect = sign
    jwt = await instance_assertion(signer, key)({"aud": "trufo-ra"})
    header, body, signature = jwt.split(".")
    assert json.loads(urlsafe_b64decode(body + "=="))["aud"] == "trufo-ra"
    raw = urlsafe_b64decode(signature + "==")
    assert len(raw) == 64
    der = encode_dss_signature(
        int.from_bytes(raw[:32], "big"), int.from_bytes(raw[32:], "big")
    )
    priv.public_key().verify(
        der, f"{header}.{body}".encode(), ec.ECDSA(hashes.SHA256())
    )
    signer.sign_bytes.side_effect = None
    signer.sign_bytes.return_value = [
        Signature("other", 1, "DER", "detached", "ES256", der)
    ]
    with pytest.raises(ValueError):
        await instance_assertion(signer, key)({"aud": "trufo-ra"})
