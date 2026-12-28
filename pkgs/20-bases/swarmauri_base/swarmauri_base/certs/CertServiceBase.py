from __future__ import annotations

from abc import abstractmethod
from typing import Annotated, Literal, Never

from pydantic import Field
from swarmauri_core.certs.ICertService import ICertService

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class CertServiceBase(ICertService, ComponentBase):
    """Abstract base class for certificate services compliant with RFC 5280 and
    RFC 2986."""

    resource: Annotated[
        str, resource_aliases(ResourceTypes.CERT_SERVICE.value, "Crypto")
    ] = Field(default=ResourceTypes.CERT_SERVICE.value, frozen=True)
    type: Literal["CertServiceBase"] = "CertServiceBase"

    # Capability probe
    @abstractmethod
    def supports(self):
        raise NotImplementedError("supports() must be implemented by subclass")

    def _unsupported_certificate_operation(
        self, operation: str, *aliases: str
    ) -> Never:
        """Report inconsistent feature declarations separately."""
        features = self.supports().get("features", ())
        if set(features).intersection((operation, *aliases)):
            raise RuntimeError(
                f"{type(self).__name__} advertises missing {operation}"
            )
        raise NotImplementedError(f"{operation} unsupported")

    # CSR
    async def create_csr(self, *a, **kw):
        self._unsupported_certificate_operation("create_csr", "csr")

    # Self-signed certificate
    async def create_self_signed(self, *a, **kw):
        self._unsupported_certificate_operation(
            "create_self_signed", "self_signed"
        )

    # CA-signed certificate
    async def sign_cert(self, *a, **kw):
        self._unsupported_certificate_operation("sign_cert", "sign")

    # Verification
    async def verify_cert(self, *a, **kw):
        self._unsupported_certificate_operation("verify_cert", "verify")

    # Parsing
    async def parse_cert(self, *a, **kw):
        self._unsupported_certificate_operation("parse_cert", "parse")
