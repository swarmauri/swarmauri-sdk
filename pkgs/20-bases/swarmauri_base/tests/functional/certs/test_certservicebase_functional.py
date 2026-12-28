import pytest
from swarmauri_core.certs.ICertService import SubjectSpec
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_base.crypto import CryptoKeyRefBase
from swarmauri_core.crypto import ICryptoKeyRef

from swarmauri_base.certs import CertServiceBase


class MinimalCertService(CertServiceBase):
    def supports(self):
        return {"features": ("csr",)}

    async def create_csr(self, key: ICryptoKeyRef, subject: SubjectSpec, **kw):
        return b"csr"

    async def create_self_signed(
        self, key: ICryptoKeyRef, subject: SubjectSpec, **kw
    ):
        return b"cert"

    async def sign_cert(self, csr, ca_key, **kw):
        return b"cert"

    async def verify_cert(self, cert, **kw):
        return {"valid": True}

    async def parse_cert(self, cert, **kw):
        return {"subject": {}}


@pytest.mark.acceptance
@pytest.mark.asyncio
async def test_minimal_service_create_csr() -> None:
    svc = MinimalCertService()
    key = CryptoKeyRefBase(
        kid="k1",
        version=1,
        key_type=KeyType.ED25519,
        uses=(KeyUse.SIGN,),
        export_policy=ExportPolicy.PUBLIC_ONLY,
    )
    subject: SubjectSpec = {"CN": "example"}
    csr = await svc.create_csr(key, subject)
    assert csr == b"csr"
