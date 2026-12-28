"""Optional support for opaque key references."""

from typing import Protocol, runtime_checkable

from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef


@runtime_checkable
class IKeyReferenceResolver(Protocol):
    async def get_key_by_ref(
        self,
        key_ref: str,
        *,
        include_secret: bool = False,
    ) -> ICryptoKeyRef:
        """Resolve an opaque key reference into a :class:`ICryptoKeyRef` instance."""
