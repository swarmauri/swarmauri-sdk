from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.vaults import VaultBase
from swarmauri_credentialrecords_default import (
    CredentialUseResult,
    VaultStatus,
)
from swarmauri_base.credential_use.enums import Outcome


def outcome(ok):
    return CredentialUseResult(
        Outcome.COMPLETED if ok is True else Outcome.DENIED
    )


@ComponentBase.register_model()
class GSvaultVault(VaultBase):
    type: Literal["GSvaultVault"] = "GSvaultVault"

    async def status(self, request):
        return VaultStatus(*self.client.status())

    async def request_unlock(self, request):
        return outcome(self.client.request_unlock())

    async def lock(self, request):
        return outcome(self.client.lock())

    async def verify(self, request):
        return outcome(self.client.verify())
