from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_brokers import CredentialBrokerBase
from swarmauri_credentialrecords_default import CredentialUseResult
from swarmauri_base.credential_use.enums import Outcome


def outcome(ok):
    return CredentialUseResult(
        Outcome.COMPLETED if ok is True else Outcome.DENIED
    )


@ComponentBase.register_model()
class GSvaultCredentialBroker(CredentialBrokerBase):
    type: Literal["GSvaultCredentialBroker"] = "GSvaultCredentialBroker"

    def supports_action(self, action):
        return action in self.client.actions()

    def _operation(self, r):
        if not r.reference:
            raise PermissionError("selection required")
        return self.client.operation(
            r.caller,
            r.target.tenant,
            r.target.origin,
            r.action,
            r.correlation_id,
            r.reference.id,
            r.reference.revision,
            r.scopes,
        )

    async def authorize(self, request):
        return outcome(self.client.authorize(self._operation(request)))

    async def invoke(self, request):
        return outcome(self.client.invoke(self._operation(request)))

    async def cancel(self, request):
        return outcome(self.client.cancel(self._operation(request)))

    async def session_status(self, request):
        return outcome(
            self.client.session(
                request.caller, request.target.tenant, request.target.origin
            )
        )

    async def revoke(self, request):
        return outcome(
            self.client.session(
                request.caller,
                request.target.tenant,
                request.target.origin,
                revoke=True,
            )
        )
