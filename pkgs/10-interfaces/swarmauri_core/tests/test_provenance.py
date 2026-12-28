import pytest
from swarmauri_core.provenance import IProvenance
from swarmauri_standard.records.provenance import VerificationResult
from swarmauri_base.provenance.enums import Status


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
