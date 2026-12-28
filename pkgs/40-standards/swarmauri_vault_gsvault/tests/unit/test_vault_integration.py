import asyncio
from types import SimpleNamespace

import pytest
from swarmauri_credentialrecords_default import (
    CredentialRef,
    CredentialRequest,
    CredentialTarget,
)
from swarmauri_base.credential_use.enums import Outcome
from swarmauri_vault_gsvault import GSvaultVault

q = CredentialRequest(
    "me",
    CredentialTarget("t", "https://example.test"),
    "login",
    "tx",
    CredentialRef("id", 1),
)


@pytest.mark.unit
def test_locked():
    x = GSvaultVault(
        client=SimpleNamespace(
            status=lambda: (True, ()), request_unlock=lambda: False
        )
    )
    assert asyncio.run(x.status(q)).locked
    assert asyncio.run(x.request_unlock(q)).outcome == Outcome.DENIED
