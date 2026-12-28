import asyncio
from types import SimpleNamespace

import pytest
from swarmauri_credentialrecords_default import (
    CredentialRef,
    CredentialRequest,
    CredentialTarget,
)
from swarmauri_base.credential_use.enums import Outcome
from swarmauri_credentialbroker_gsvault import GSvaultCredentialBroker

q = CredentialRequest(
    "me",
    CredentialTarget("t", "https://example.test"),
    "login",
    "tx",
    CredentialRef("id", 1),
)


@pytest.mark.unit
def test_broker():
    b = GSvaultCredentialBroker(
        client=SimpleNamespace(
            operation=lambda *args: SimpleNamespace(
                caller=args[0], revision=args[6]
            ),
            authorize=lambda op: op.caller == "me" and op.revision == 1,
            invoke=lambda op: False,
        )
    )
    assert asyncio.run(b.authorize(q)).outcome == Outcome.COMPLETED
    assert asyncio.run(b.invoke(q)).outcome == Outcome.DENIED
