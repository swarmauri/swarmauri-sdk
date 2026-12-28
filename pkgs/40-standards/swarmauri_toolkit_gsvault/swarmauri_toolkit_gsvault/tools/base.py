"""Only trusted host code supplies the operation parameters."""

from typing import ClassVar

from pydantic import ConfigDict, PrivateAttr
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_credentialrecords_default import CredentialRequest
from swarmauri_base.credential_use.enums import Outcome


class ScopedTool(ToolBase):
    model_config = ConfigDict(extra="forbid")
    action: ClassVar[str]
    _factory = PrivateAttr()
    _broker = PrivateAttr()
    _provider = PrivateAttr()
    _authenticator = PrivateAttr()
    _vault = PrivateAttr()

    def __init__(
        self,
        *,
        request_factory=None,
        broker=None,
        provider=None,
        authenticator=None,
        vault=None,
        **data,
    ):
        super().__init__(**data)
        self._factory = request_factory
        self._broker = broker
        self._provider = provider
        self._authenticator = authenticator
        self._vault = vault

    async def __call__(self):
        if self._factory is None:
            return {"outcome": "unsupported"}
        try:
            request = self._factory()
            if (
                type(request) is not CredentialRequest
                or request.action != self.action
            ):
                raise PermissionError()
            if self.action == "status":
                state = await self._vault.status(request)
                return {"locked": bool(state.locked)}
            if self.action == "authenticate":
                result = await self._authenticator.authenticate(request)
            elif self.action == "logout":
                result = await self._broker.revoke(request)
            elif self.action == "session":
                result = await self._broker.session_status(request)
            else:
                try:
                    ref = await self._provider.resolve(request)
                except LookupError:
                    return {"outcome": "selection_required"}
                request = request.revised(reference=ref)
                result = await self._broker.authorize(request)
                if result.outcome == Outcome.COMPLETED:
                    try:
                        result = await self._broker.invoke(request)
                    except BaseException:
                        await self._broker.cancel(request)
                        raise
            return {"outcome": Outcome(result.outcome).value}
        except Exception:  # noqa: BLE001 - never forward host exception text to tools
            return {"outcome": "denied"}
