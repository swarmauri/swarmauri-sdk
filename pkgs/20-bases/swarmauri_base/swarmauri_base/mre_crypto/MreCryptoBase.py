"""Base class for multi-recipient encryption providers."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Iterable, Mapping, Sequence
from typing import Annotated, Literal

from pydantic import Field
from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef
from swarmauri_core.crypto.types import Alg
from swarmauri_core.mre_crypto.IMreCrypto import (
    IMreCrypto,
    IMultiRecipientEnvelope,
    RecipientId,
)

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.mre_crypto.enums import MreMode


@ComponentBase.register_model()
class MreCryptoBase(IMreCrypto, ComponentBase):
    """Default NotImplemented implementations for :class:`IMreCrypto`."""

    resource: Annotated[
        str, resource_aliases(ResourceTypes.MRE_CRYPTO.value, "Crypto")
    ] = Field(default=ResourceTypes.MRE_CRYPTO.value, frozen=True)
    type: Literal["MreCryptoBase"] = "MreCryptoBase"

    # ------------------------------------------------------------------
    @abstractmethod
    def supports(self) -> dict[str, Iterable[str | MreMode]]:
        raise NotImplementedError("supports() must be implemented by subclass")

    # ------------------------------------------------------------------
    @abstractmethod
    async def encrypt_for_many(
        self,
        recipients: Sequence[ICryptoKeyRef],
        pt: bytes,
        *,
        payload_alg: Alg | None = None,
        recipient_alg: Alg | None = None,
        mode: MreMode | str | None = None,
        aad: bytes | None = None,
        shared: Mapping[str, bytes] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> IMultiRecipientEnvelope:
        raise NotImplementedError(
            "encrypt_for_many() must be implemented by subclass"
        )

    # ------------------------------------------------------------------
    @abstractmethod
    async def open_for(
        self,
        my_identity: ICryptoKeyRef,
        env: IMultiRecipientEnvelope,
        *,
        aad: bytes | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bytes:
        raise NotImplementedError("open_for() must be implemented by subclass")

    # ------------------------------------------------------------------
    @abstractmethod
    async def open_for_many(
        self,
        my_identities: Sequence[ICryptoKeyRef],
        env: IMultiRecipientEnvelope,
        *,
        aad: bytes | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bytes:
        raise NotImplementedError(
            "open_for_many() must be implemented by subclass"
        )

    # ------------------------------------------------------------------
    @abstractmethod
    async def rewrap(
        self,
        env: IMultiRecipientEnvelope,
        *,
        add: Sequence[ICryptoKeyRef] | None = None,
        remove: Sequence[RecipientId] | None = None,
        recipient_alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> IMultiRecipientEnvelope:
        raise NotImplementedError("rewrap() must be implemented by subclass")
