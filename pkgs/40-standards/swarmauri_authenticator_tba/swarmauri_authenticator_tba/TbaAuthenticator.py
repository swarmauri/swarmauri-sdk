from time import monotonic
from typing import Literal

from swarmauri_base.authenticators import AuthenticatorBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_credentialrecords_default import CredentialUseResult
from swarmauri_base.credential_use.enums import Outcome


def outcome(ok):
    return CredentialUseResult(
        Outcome.COMPLETED if ok is True else Outcome.DENIED
    )


@ComponentBase.register_model()
class TbaAuthenticator(AuthenticatorBase):
    type: Literal["TbaAuthenticator"] = "TbaAuthenticator"

    def __init__(self, *, interaction=None, **kwargs):
        super().__init__(**kwargs)
        self._interaction = interaction
        self._pending = {}

    def _remember(self, request, challenge):
        now = monotonic()
        self._pending = {k: v for k, v in self._pending.items() if v[2] > now}
        if (
            request.correlation_id in self._pending
            or len(self._pending) >= 128
        ):
            return outcome(False)
        self._pending[request.correlation_id] = (request, challenge, now + 60)
        return CredentialUseResult(Outcome.APPROVAL_REQUIRED)

    def _fields(self, r):
        return {
            "subject_hint": r.caller,
            "tenant_id": r.target.tenant,
            "credential_id": r.reference.id if r.reference else None,
            "request_context": {
                "origin": r.target.origin,
                "action": r.action,
                "revision": r.reference.revision if r.reference else None,
                "scopes": r.scopes,
                "correlation_id": r.correlation_id,
            },
        }

    async def authenticate(self, request):
        from tba_contracts_identity.authenticators import AuthenticationRequest

        data = self._fields(request)
        if self._interaction:
            data["presented_secret"] = self._interaction(request, None)
        try:
            result = await self.client.authenticate(
                AuthenticationRequest(**data)
            )
        except NotImplementedError:
            return CredentialUseResult(Outcome.UNSUPPORTED)
        if result.challenge is not None:
            return self._remember(request, result.challenge)
        return outcome(result.succeeded)

    async def start_challenge(self, request):
        from tba_contracts_identity.authenticators import ChallengeStartRequest

        if not hasattr(self.client, "start_challenge"):
            return CredentialUseResult(Outcome.UNSUPPORTED)
        challenge = await self.client.start_challenge(
            ChallengeStartRequest(**self._fields(request))
        )
        return self._remember(request, challenge)

    async def finish_challenge(self, request):
        from tba_contracts_identity.authenticators import (
            ChallengeFinishRequest,
        )

        pair = self._pending.pop(request.correlation_id, None)
        if (
            not pair
            or pair[2] <= monotonic()
            or pair[0] != request
            or not self._interaction
        ):
            return outcome(False)
        response = self._interaction(request, pair[1])
        if response is None:
            return outcome(False)
        result = await self.client.finish_challenge(
            ChallengeFinishRequest(
                challenge_id=pair[1].challenge_id,
                challenge_response=response,
                **self._fields(request),
            )
        )
        return outcome(result.succeeded)

    def cancel(self, request):
        self._pending.pop(request.correlation_id, None)
