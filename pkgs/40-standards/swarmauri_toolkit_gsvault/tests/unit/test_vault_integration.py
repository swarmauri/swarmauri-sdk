import asyncio

import pytest
from swarmauri_credentialrecords_default import (
    CredentialRef,
    CredentialRequest,
    CredentialTarget,
    CredentialUseResult,
    VaultStatus,
)
from swarmauri_base.credential_use.enums import Outcome
from swarmauri_toolkit_gsvault import GSvaultToolkit
from swarmauri_toolkit_gsvault.tools import ACTIONS


class Resources:
    async def resolve(self, q):
        return CredentialRef("id", 1)

    async def invoke(self, q):
        return CredentialUseResult(Outcome.COMPLETED)

    authorize = revoke = session_status = authenticate = invoke

    async def status(self, q):
        return VaultStatus(True)


@pytest.mark.unit
def test_actions():
    resource = Resources()
    make = {
        a: lambda a=a: CredentialRequest(
            "me", CredentialTarget("team", "https://example.test"), a, "tx"
        )
        for a in ACTIONS
    }
    kit = GSvaultToolkit.compose(
        requests=make,
        provider=resource,
        broker=resource,
        vault=resource,
        authenticator=resource,
    )
    assert len(kit) == 9
    for action in ACTIONS:
        tool = kit.get_tool_by_name("vault_" + action)
        with pytest.raises(TypeError):
            asyncio.run(tool(secret="canary"))
        assert asyncio.run(tool()) == (
            {"locked": True}
            if action == "status"
            else {"outcome": "completed"}
        )
        assert "canary" not in tool.model_dump_json()
    assert len(GSvaultToolkit.compose(requests=make)) == 0


@pytest.mark.unit
def test_host_capabilities():
    class Unsupported(Resources):
        def supports_action(self, action):
            return False

    assert (
        len(
            GSvaultToolkit.compose(
                requests={"ssh": lambda: None},
                provider=Resources(),
                broker=Unsupported(),
            )
        )
        == 0
    )
