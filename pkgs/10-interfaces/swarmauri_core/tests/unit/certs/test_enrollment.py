from inspect import isabstract
import pytest
from swarmauri_core.certs import ICertificateEnrollment


@pytest.mark.unit
def test_enrollment_contract():
    assert isabstract(ICertificateEnrollment)
    assert ICertificateEnrollment.__abstractmethods__ == {
        "submit_csr",
        "get_order",
        "retrieve_certificate",
        "renew_certificate",
        "revoke_certificate",
    }
