from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, Mapping

from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef
from .IKeySpec import IKeySpec


class IKeyAdministration(ABC):
    """Provider capability for create_key, import_key, rotate_key, destroy_key. Encapsulates no provider state."""

    @abstractmethod
    async def create_key(self, spec: IKeySpec) -> ICryptoKeyRef:
        """Generate a new key and return a ICryptoKeyRef."""

    @abstractmethod
    async def import_key(
        self,
        spec: IKeySpec,
        material: bytes,
        *,
        public: bytes | None = None,
    ) -> ICryptoKeyRef:
        """Import an existing key and return its ICryptoKeyRef."""

    @abstractmethod
    async def rotate_key(
        self, kid: str, *, spec_overrides: dict | None = None
    ) -> ICryptoKeyRef:
        """Create a new version for an existing key."""

    @abstractmethod
    async def destroy_key(self, kid: str, version: int | None = None) -> bool:
        """Destroy a key or specific version."""


class IKeyLookup(ABC):
    """Provider capability for get_key, list_versions. Encapsulates no provider state."""

    @abstractmethod
    async def get_key(
        self,
        kid: str,
        version: int | None = None,
        *,
        include_secret: bool = False,
    ) -> ICryptoKeyRef:
        """Fetch a ICryptoKeyRef for the given key id/version."""

    @abstractmethod
    async def list_versions(self, kid: str) -> tuple[int, ...]:
        """Return available versions for a key."""


class IPublicKeyExport(ABC):
    """Provider capability for get_public_jwk, jwks. Encapsulates no provider state."""

    @abstractmethod
    async def get_public_jwk(
        self, kid: str, version: int | None = None
    ) -> dict:
        """Return an RFC 7517 JWK for the public portion of the key."""

    @abstractmethod
    async def jwks(self, *, prefix_kids: str | None = None) -> dict:
        """Return a JWKS document containing the latest versions of keys."""


class IKeyDerivation(ABC):
    """Provider capability for hkdf. Encapsulates no provider state."""

    @abstractmethod
    async def hkdf(
        self, ikm: bytes, *, salt: bytes, info: bytes, length: int
    ) -> bytes:
        """Derive key material using HKDF-SHA256."""


class IRandomBytes(ABC):
    """Provider capability for random_bytes. Encapsulates no provider state."""

    @abstractmethod
    async def random_bytes(self, n: int) -> bytes:
        """Return ``n`` cryptographically secure random bytes."""


class IKeyProvider(
    IKeyAdministration,
    IKeyLookup,
    IPublicKeyExport,
    IKeyDerivation,
    IRandomBytes,
):
    """Stable, minimal surface for key lifecycle and randomness/KDF utilities.

    Implementations MUST populate the ``fingerprint`` attribute on returned
    ICryptoKeyRef instances. The fingerprint is
        a
    provider-defined stable identifier derived from the key's material or
    public
    representation.
    """

    @abstractmethod
    def supports(self) -> Mapping[str, Iterable[str]]:
        """Return capability map for this provider."""
