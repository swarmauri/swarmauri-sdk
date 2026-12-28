"""Base class for detached signing providers."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import AsyncIterable, Iterable, Mapping, Sequence
from typing import Annotated, Literal

from pydantic import Field
from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef
from swarmauri_core.crypto.types import Alg
from swarmauri_core.signing.ISigning import (
    ByteStream,
    Canon,
    Envelope,
    ISigning,
)
from swarmauri_core.signing.types import ISignature

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


async def _stream_to_bytes(stream: ByteStream) -> bytes:
    """
    Collect a synchronous or asynchronous byte stream into a single buffer.
    """

    if isinstance(stream, (bytes, bytearray)):
        return bytes(stream)

    chunks = bytearray()

    if isinstance(stream, AsyncIterable):
        async for chunk in stream:
            if not isinstance(chunk, (bytes, bytearray)):
                raise TypeError("Stream yielded non-bytes chunk")
            chunks.extend(chunk)
        return bytes(chunks)

    if isinstance(stream, Iterable):
        for chunk in stream:
            if not isinstance(chunk, (bytes, bytearray)):
                raise TypeError("Stream yielded non-bytes chunk")
            chunks.extend(chunk)
        return bytes(chunks)

    raise TypeError(
        "Unsupported stream type; expected bytes or iterable of bytes"
    )


@ComponentBase.register_model()
class SigningBase(ISigning, ComponentBase):
    """Shared signing adapters with explicit envelope opt-in."""

    resource: Annotated[
        str, resource_aliases(ResourceTypes.SIGNING.value, "Crypto")
    ] = Field(default=ResourceTypes.SIGNING.value, frozen=True)
    type: Literal["SigningBase"] = "SigningBase"

    # ------------------------------------------------------------------
    @abstractmethod
    def supports(self) -> Mapping[str, Iterable[str]]:
        raise NotImplementedError("supports() must be implemented by subclass")

    # ------------------------------------------------------------------
    @abstractmethod
    async def sign_bytes(
        self,
        key: ICryptoKeyRef,
        payload: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        raise NotImplementedError(
            "sign_bytes() must be implemented by subclass"
        )

    # ------------------------------------------------------------------
    async def sign_digest(
        self,
        key: ICryptoKeyRef,
        digest: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """Default digest handling routes through :meth:`sign_bytes`.

        Subclasses that override :meth:`sign_bytes` to call :meth:`sign_digest`
        must also provide their own :meth:`sign_digest` implementation to avoid
        creating a mutual recursion.
        """

        return await self.sign_bytes(key, digest, alg=alg, opts=opts)

    # ------------------------------------------------------------------
    @abstractmethod
    async def verify_bytes(
        self,
        payload: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        raise NotImplementedError(
            "verify_bytes() must be implemented by subclass"
        )

    # ------------------------------------------------------------------
    async def verify_digest(
        self,
        digest: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        """Default digest verification routes through :meth:`verify_bytes`.

        As with :meth:`sign_digest`, subclasses that redirect
        :meth:`verify_bytes` to :meth:`verify_digest` should override this
        method directly to avoid recursion.
        """

        return await self.verify_bytes(
            digest,
            signatures,
            require=require,
            opts=opts,
        )

    # ------------------------------------------------------------------
    async def sign_stream(
        self,
        key: ICryptoKeyRef,
        payload: ByteStream,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        data = await _stream_to_bytes(payload)
        return await self.sign_bytes(key, data, alg=alg, opts=opts)

    # ------------------------------------------------------------------
    async def verify_stream(
        self,
        payload: ByteStream,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        data = await _stream_to_bytes(payload)
        return await self.verify_bytes(
            data, signatures, require=require, opts=opts
        )

    # ------------------------------------------------------------------
    async def canonicalize_envelope(
        self,
        env: Envelope,
        *,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bytes:
        caps = self.supports()
        if any("envelope" in caps.get(k, ()) for k in ("signs", "verifies")):
            raise RuntimeError("Missing envelope canonicalizer")
        raise NotImplementedError("Envelope canonicalization unsupported")

    # ------------------------------------------------------------------
    async def sign_envelope(
        self,
        key: ICryptoKeyRef,
        env: Envelope,
        *,
        alg: Alg | None = None,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        if "envelope" not in self.supports().get("signs", ()):
            raise NotImplementedError("sign_envelope unsupported")
        payload = await self.canonicalize_envelope(env, canon=canon, opts=opts)
        return await self.sign_bytes(key, payload, alg=alg, opts=opts)

    # ------------------------------------------------------------------
    async def verify_envelope(
        self,
        env: Envelope,
        signatures: Sequence[ISignature],
        *,
        canon: Canon | None = None,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        if "envelope" not in self.supports().get("verifies", ()):
            raise NotImplementedError("verify_envelope unsupported")
        payload = await self.canonicalize_envelope(env, canon=canon, opts=opts)
        return await self.verify_bytes(
            payload, signatures, require=require, opts=opts
        )
