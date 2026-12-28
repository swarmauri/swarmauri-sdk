from __future__ import annotations

from collections.abc import Mapping

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pop import PopVerifierBase, RequestContext, sha256_b64u
from swarmauri_base.pop.enums import BindType, Feature, PoPKind
from swarmauri_base.pop.errors import PoPBindingError, PoPParseError
from swarmauri_base.pop import CnfBinding, PoPVerifyPolicy
from swarmauri_core.pop import ICnfBinding


@ComponentBase.register_type(PopVerifierBase, "X509PoPVerifier")
class X509PoPVerifier(PopVerifierBase):
    """Verifier for TLS client-certificate proof-of-possession."""

    binding_factory = CnfBinding
    policy_factory = PoPVerifyPolicy

    def __init__(self) -> None:
        super().__init__(
            kind=PoPKind.X509,
            # No detached header; proof is in the TLS handshake
            header_name="",
            features=Feature.MTLS,
            algorithms=("tls13-handshake",),
        )

    def _extract_proof(self, req):  # type: ignore[override]
        return ""

    async def verify_http(
        self, req, cnf, *, policy=None, replay=None, keys=None, extras=None
    ):
        await self._verify_header(
            self._verify_core,
            req,
            cnf,
            policy=policy,
            replay=replay,
            keys=keys,
            extras=extras,
        )

    async def _verify_core(
        self,
        proof: str,
        context: RequestContext,
        cnf: ICnfBinding,
        *,
        replay,
        keys,
        extras: Mapping[str, object],
    ) -> None:
        self._enforce_bind_type(
            cnf, context.policy, expected=BindType.X5T_S256
        )

        cert_bytes = extras.get("peer_cert_der")
        if cert_bytes is None:
            raise PoPParseError(
                "peer_cert_der extra is required for X.509 PoP"
            )
        if not isinstance(cert_bytes, (bytes, bytearray)):
            raise PoPParseError("peer_cert_der must be bytes")

        thumb = sha256_b64u(bytes(cert_bytes))
        if thumb != cnf.value_b64u:
            raise PoPBindingError(
                "mTLS certificate thumbprint does not match cnf"
            )
