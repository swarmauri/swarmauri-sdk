import asyncio
from types import SimpleNamespace

import pytest
from swarmauri_authenticator_tba import TbaAuthenticator
from swarmauri_credentialrecords_default import (
    CredentialRef,
    CredentialRequest,
    CredentialTarget,
)
from swarmauri_base.credential_use.enums import Outcome
from tba_contracts_identity.authenticators import AuthenticationResult

q = CredentialRequest(
    "me",
    CredentialTarget("t", "https://example.test"),
    "login",
    "tx",
    CredentialRef("id", 1),
)


class Client:
    async def authenticate(self, r):
        return AuthenticationResult(
            "succeeded" if r.tenant_id == "t" else "failed"
        )

    async def start_challenge(self, r):
        return SimpleNamespace(challenge_id="id")

    async def finish_challenge(self, r):
        return AuthenticationResult(
            "succeeded" if r.challenge_response == {"ok": True} else "failed"
        )


@pytest.mark.unit
def test_challenge():
    x = TbaAuthenticator(client=Client(), interaction=lambda *a: {"ok": True})
    assert asyncio.run(x.authenticate(q)).outcome == Outcome.COMPLETED
    assert (
        asyncio.run(x.start_challenge(q)).outcome == Outcome.APPROVAL_REQUIRED
    )
    assert asyncio.run(x.finish_challenge(q)).outcome == Outcome.COMPLETED
    assert asyncio.run(x.finish_challenge(q)).outcome == Outcome.DENIED
