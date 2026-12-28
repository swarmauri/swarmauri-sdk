import pytest
from swarmauri_certservice_est.order import CertificateOrder
from swarmauri_base.certs import EnrollmentStatus as S


@pytest.mark.unit
def test_certificate_order():
    assert CertificateOrder("id", S.PENDING, retry_after=0).chain == ()
    assert CertificateOrder("id", S.ISSUED, (b"der",)).retry_after is None
    for state, chain, delay in [
        (S.ISSUED, (), None),
        (S.DENIED, (b"x",), None),
        (S.PENDING, (), -1),
        (S.FAILED, (), 1),
    ]:
        with pytest.raises(ValueError):
            CertificateOrder("id", state, chain, delay)
