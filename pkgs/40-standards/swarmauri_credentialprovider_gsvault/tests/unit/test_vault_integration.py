import asyncio
from dataclasses import replace
from types import SimpleNamespace

import pytest
from swarmauri_core.credential_use import (
    CredentialRef,
    CredentialRequest,
    CredentialTarget,
)
from swarmauri_credentialprovider_gsvault import GSvaultCredentialProvider

q = CredentialRequest(
    "me",
    CredentialTarget("t", "https://example.test"),
    "login",
    "tx",
    CredentialRef("id", 1),
)


@pytest.mark.unit
def test_selection():
    item = SimpleNamespace(ident="id", revision=1)
    x = GSvaultCredentialProvider(
        client=SimpleNamespace(candidates=lambda *args: [item, item])
    )
    with pytest.raises(LookupError):
        asyncio.run(x.resolve(replace(q, reference=None)))
    with pytest.raises(PermissionError):
        asyncio.run(x.resolve(replace(q, reference=CredentialRef("id", 2))))
