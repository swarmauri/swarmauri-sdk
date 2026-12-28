import asyncio
import pytest
from swarmauri_base.certs import CertificateEnrollmentBase, CertServiceBase
from swarmauri_core.certs import ICertificateEnrollment


@pytest.mark.unit
def test_enrollment_is_optional():
    service = CertificateEnrollmentBase()
    assert isinstance(service, CertServiceBase)
    assert isinstance(service, ICertificateEnrollment)
    assert not service.supports()["features"]
    with pytest.raises(NotImplementedError):
        asyncio.run(service.submit_csr(b"csr"))
