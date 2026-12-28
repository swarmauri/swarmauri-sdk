"""Base class for cryptography plugins.

Encryption, sealing and encapsulation depend on advertised capabilities.
Reject absent operations and report inconsistent capability declarations.
"""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Iterable
from typing import Literal, Never

from pydantic import Field
from swarmauri_core.crypto.ICrypto import ICrypto
from swarmauri_core.crypto.IAEADCiphertext import IAEADCiphertext
from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef
from swarmauri_core.crypto.IWrappedKey import IWrappedKey
from swarmauri_core.crypto.types import Alg

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class CryptoBase(ICrypto, ComponentBase):
    resource: str | None = Field(
        default=ResourceTypes.CRYPTO.value, frozen=True
    )
    type: Literal["CryptoBase"] = "CryptoBase"

    # ─────────────────────────── capabilities ───────────────────────────
    @abstractmethod
    def supports(self) -> dict[str, Iterable[Alg]]:
        raise NotImplementedError("supports() must be implemented by subclass")

    def _unsupported_operation(self, operation: str) -> Never:
        """Reject unsupported operations and inconsistent capability maps."""
        if self.supports().get(operation):
            raise RuntimeError(f"Advertised {operation} has no implementation")
        raise NotImplementedError(f"{operation} unsupported")

    # ─────────────────────────── symmetric AEAD ─────────────────────────
    async def encrypt(
        self,
        key: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Alg | None = None,
        aad: bytes | None = None,
        nonce: bytes | None = None,
    ) -> IAEADCiphertext:
        self._unsupported_operation("encrypt")

    async def decrypt(
        self,
        key: ICryptoKeyRef,
        ct: IAEADCiphertext,
        *,
        aad: bytes | None = None,
    ) -> bytes:
        self._unsupported_operation("decrypt")

    # ─────────────────────────── wrap / unwrap ──────────────────────────
    async def wrap(
        self,
        kek: ICryptoKeyRef,
        *,
        dek: bytes | None = None,
        wrap_alg: Alg | None = None,
        nonce: bytes | None = None,
        aad: bytes | None = None,
    ) -> IWrappedKey:
        self._unsupported_operation("wrap")

    async def unwrap(
        self,
        kek: ICryptoKeyRef,
        wrapped: IWrappedKey,
        *,
        aad: bytes | None = None,
    ) -> bytes:
        self._unsupported_operation("unwrap")

    # ─────────────────────────── seal / unseal ──────────────────────────
    async def seal(
        self,
        recipient: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        self._unsupported_operation("seal")

    async def unseal(
        self,
        recipient_priv: ICryptoKeyRef,
        sealed: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        self._unsupported_operation("unseal")

    # ─────────────────────────── encaps / decaps ─────────────────────────
    async def encaps(
        self,
        recipient: ICryptoKeyRef,
        *,
        alg: Alg | None = None,
    ) -> tuple[bytes, bytes]:
        self._unsupported_operation("encaps")

    async def decaps(
        self,
        recipient_priv: ICryptoKeyRef,
        encapsulated_key: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        self._unsupported_operation("decaps")
