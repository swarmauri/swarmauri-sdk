from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Iterable, Mapping, Sequence

from swarmauri_core.crypto.ICryptoKeyRef import (
    ICryptoKeyRef,
)  # kid, version, material/public, export_policy, uses, tags

from swarmauri_specs.certs import (
    SubjectSpec as SubjectSpec,
    AltNameSpec as AltNameSpec,
    BasicConstraintsSpec as BasicConstraintsSpec,
    KeyUsageSpec as KeyUsageSpec,
    ExtendedKeyUsageSpec as ExtendedKeyUsageSpec,
    NameConstraintsSpec as NameConstraintsSpec,
    CertExtensionSpec as CertExtensionSpec,
)

# Common alias for PEM/DER bytes
CertBytes = bytes
CsrBytes = bytes


class ICertService(ABC):
    """X.509 / CSR service surface following RFC 5280 and RFC 2986."""

    # ------------------------------------------------------------------
    # capability probe
    # ------------------------------------------------------------------

    @abstractmethod
    def supports(self) -> Mapping[str, Iterable[str]]:
        """Report advertised capabilities."""
        ...

    # ------------------------------------------------------------------
    # CSR (PKCS#10 - RFC 2986)
    # ------------------------------------------------------------------

    @abstractmethod
    async def create_csr(
        self,
        key: ICryptoKeyRef,
        subject: SubjectSpec,
        *,
        san: AltNameSpec | None = None,
        extensions: CertExtensionSpec | None = None,
        sig_alg: str | None = None,
        challenge_password: str | None = None,
        output_der: bool = False,
        opts: dict[str, Any] | None = None,
    ) -> CsrBytes:
        """Build and sign a PKCS#10 CSR (RFC 2986) using 'key'."""
        ...

    # ------------------------------------------------------------------
    # Certificates (self-signed / CA) - RFC 5280
    # ------------------------------------------------------------------

    @abstractmethod
    async def create_self_signed(
        self,
        key: ICryptoKeyRef,
        subject: SubjectSpec,
        *,
        serial: int | None = None,
        not_before: int | None = None,
        not_after: int | None = None,
        extensions: CertExtensionSpec | None = None,
        sig_alg: str | None = None,
        output_der: bool = False,
        opts: dict[str, Any] | None = None,
    ) -> CertBytes:
        """Create a self-signed certificate using 'key' as both subject and
        issuer."""
        ...

    @abstractmethod
    async def sign_cert(
        self,
        csr: CsrBytes,
        ca_key: ICryptoKeyRef,
        *,
        issuer: SubjectSpec | None = None,
        ca_cert: CertBytes | None = None,
        serial: int | None = None,
        not_before: int | None = None,
        not_after: int | None = None,
        extensions: CertExtensionSpec | None = None,
        sig_alg: str | None = None,
        output_der: bool = False,
        opts: dict[str, Any] | None = None,
    ) -> CertBytes:
        """Issue an end-entity or intermediate certificate from a CSR."""
        ...

    # ------------------------------------------------------------------
    # verification
    # ------------------------------------------------------------------

    @abstractmethod
    async def verify_cert(
        self,
        cert: CertBytes,
        *,
        trust_roots: Sequence[CertBytes] | None = None,
        intermediates: Sequence[CertBytes] | None = None,
        check_time: int | None = None,
        check_revocation: bool = False,
        opts: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Verify an X.509 certificate and optionally its chain."""
        ...

    # ------------------------------------------------------------------
    # parsing
    # ------------------------------------------------------------------

    @abstractmethod
    async def parse_cert(
        self,
        cert: CertBytes,
        *,
        include_extensions: bool = True,
        opts: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Parse an X.509 certificate into a JSON-serializable mapping."""
        ...
