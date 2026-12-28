from unittest.mock import Mock
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_openbao import OpenBaoCertService

pytestmark = pytest.mark.unit


def setup():
    client = Mock(spec=IHttpClient)
    priv = ec.generate_private_key(ec.SECP256R1())
    pub = priv.public_key().public_bytes(
        ser.Encoding.PEM, ser.PublicFormat.SubjectPublicKeyInfo
    )
    ref = KeyRef(
        "k", 2, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE, public=pub
    )
    return (
        OpenBaoCertService(
            client=client, vault="https://bao.test", name="k", version_number=2
        ),
        ref,
        priv,
    )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "error", [None, "key", "subject", "extra", "permission"]
)
async def test_pinned_csr(error):
    service, ref, priv = setup()

    async def post(method, url, *, json, follow_redirects):
        assert method == "POST" and not follow_redirects
        assert url == "https://bao.test/v1/transit/keys/k/csr"
        assert json["version"] == 2
        template = x509.load_pem_x509_csr(json["csr"].encode())
        assert template.is_signature_valid
        assert template.subject.rfc4514_string() == "CN=Demo,O=Example,C=US"
        dn = x509.Name([]) if error == "subject" else template.subject
        builder = x509.CertificateSigningRequestBuilder().subject_name(dn)
        if error == "extra":
            builder = builder.add_extension(
                x509.BasicConstraints(True, None), True
            )
        key = (
            ec.generate_private_key(ec.SECP256R1()) if error == "key" else priv
        )
        csr = builder.sign(key, hashes.SHA256())
        reply = Mock(status_code=403 if error == "permission" else 200)
        reply.json.return_value = {
            "data": {"csr": csr.public_bytes(ser.Encoding.PEM).decode()}
        }
        return reply

    service.client.arequest.side_effect = post
    request = service.create_csr(
        ref, {"CN": "Demo", "O": "Example", "C": "US"}
    )
    if error:
        with pytest.raises(ValueError):
            await request
    else:
        assert (
            x509.load_pem_x509_csr(await request).public_key()
            == priv.public_key()
        )
    assert "client" not in service.model_dump()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "change",
    [
        {"version": 3},
        {"kid": "other"},
        {"material": b"x"},
        {"public": None},
        {"uses": ()},
    ],
)
async def test_reject_before_transport(change):
    service, ref, _ = setup()
    with pytest.raises(ValueError):
        await service.create_csr(ref.model_copy(update=change), {})
    service.client.arequest.assert_not_called()


@pytest.mark.parametrize(
    "url", ["http://bao", "https://user@host", "https://host/bad"]
)
def test_origin(url):
    with pytest.raises(ValueError):
        OpenBaoCertService(
            client=Mock(spec=IHttpClient),
            vault=url,
            name="k",
            version_number=1,
        )
