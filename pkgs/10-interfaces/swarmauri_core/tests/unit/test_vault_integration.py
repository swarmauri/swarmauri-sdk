import pytest

from swarmauri_credentialrecords_default import CredentialRef, CredentialTarget


@pytest.mark.unit
def test_target():
    with pytest.raises(ValueError):
        CredentialTarget("team", "https://*.test")
    with pytest.raises(ValueError):
        CredentialRef("x", 0)
