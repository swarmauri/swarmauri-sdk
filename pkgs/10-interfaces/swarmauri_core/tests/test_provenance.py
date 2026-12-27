import pytest
from swarmauri_core.provenance import IProvenance, VerificationResult, Status


@pytest.mark.unit
def test_provenance_contract():
    assert IProvenance.__abstractmethods__ == {
        "supports",
        "create",
        "sign",
        "verify",
        "inspect",
    }
    for status in Status:
        assert VerificationResult(status).trusted == (status is Status.TRUSTED)
