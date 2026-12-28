import pytest
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

from swarmauri_certservice_scep import ScepCertService
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy


@pytest.mark.unit
@pytest.mark.asyncio
async def test_create_csr_rfc2986() -> None:
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    key_ref = CryptoKeyRef(
        kid="k1",
        version=1,
        key_type=KeyType.RSA,
        uses=(KeyUse.SIGN,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        material=pem,
    )
    svc = ScepCertService("https://scep.test", challenge_password="pass")
    csr_bytes = await svc.create_csr(
        key_ref, {"CN": "example.com"}, san={"dns": ["example.com"]}
    )
    csr = x509.load_pem_x509_csr(csr_bytes)
    cn = csr.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value
    assert cn == "example.com"
    challenge_attrs = [
        attr.value
        for attr in csr.attributes
        if attr.oid == x509.oid.AttributeOID.CHALLENGE_PASSWORD
    ]
    assert challenge_attrs, "challenge password attribute should be present"
    assert challenge_attrs[0] == b"pass"
