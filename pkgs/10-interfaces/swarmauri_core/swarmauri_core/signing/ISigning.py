"""
ISigning: Detached signing / verification interface (envelope‑agnostic).

Design goals
------------
- One interface that cleanly supports:
  • Signing/verification of raw bytes.
  • Signing/verification of pre-hashed digests.
  • Signing/verification of stream-friendly iterables of bytes.
  • Signing/verification of structured envelopes (AEAD or MRE) via
  canonicalization.
- No encryption here (kept in ICrypto/IMreCrypto).
- Multi‑signer friendly: return one or more detached signatures; verification
  can accept N signatures and enforce policy (e.g., m‑of‑n) at the caller.

Conventions
-----------
- "alg" describes the signature scheme (e.g., "Ed25519", "RSA-PSS-SHA256",
  "OpenPGP").
- Canonicalization MUST be deterministic. Implementations should document which
  canonical form(s) they support (e.g., JSON‑canonical, CBOR‑canonical).
- ICryptoKeyRef points to key material (HSM handle, KMS id, in‑memory key,
  etc.).

Typical flows
-------------
- Bytes:
    sigs = await signer.sign_bytes(my_key, b"payload", alg="Ed25519")
    ok = await signer.verify_bytes(b"payload", sigs)

- Digest:
    digest = hashlib.sha256(b"payload").digest()
    sigs = await signer.sign_digest(my_key, digest, alg="Ed25519")
    ok = await signer.verify_digest(digest, sigs)

- Stream:
    sigs = await signer.sign_stream(my_key, payload_iter, alg="Ed25519")
    ok = await signer.verify_stream(payload_iter, sigs)

- Envelopes (AEAD or MRE):
    sigs = await signer.sign_envelope(my_key, env, alg="Ed25519", canon="json")
    ok = await signer.verify_envelope(env, sigs, canon="json")

Notes
-----
- This ABC is intentionally minimal. Providers may expose additional methods,
  but must implement the surface below.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import AsyncIterable, Iterable
from typing import Mapping, Sequence, Union

from swarmauri_core.crypto.IAEADCiphertext import IAEADCiphertext
from swarmauri_core.crypto.ICryptoKeyRef import ICryptoKeyRef
from ..crypto.types import Alg
from ..mre_crypto.types import (
    IMultiRecipientEnvelope,
)  # multi‑recipient envelope
from .types import ISignature

# --------- Canonicalization tokens (stringly‑typed to avoid a hard dep)
# ---------
# Examples: "json", "json-c14n", "cbor", "dag-json", "raw" (no
# canonicalization)
Canon = str

Envelope = Union[
    IAEADCiphertext, IMultiRecipientEnvelope, Mapping[str, object]
]
StreamLike = Union[Iterable[bytes], AsyncIterable[bytes]]

ByteStream = Union[bytes, bytearray, Iterable[bytes], AsyncIterable[bytes]]


class IByteSigning(ABC):
    """Provider capability for sign_bytes, verify_bytes. Encapsulates no provider state."""

    @abstractmethod
    async def sign_bytes(
        self,
        key: ICryptoKeyRef,
        payload: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """
        Produce one or more detached signatures over raw bytes.

        Returns:
          Sequence[ISignature] (typically length 1). Multiple signatures MAY be
          returned if the provider is configured to co‑sign (e.g., hardware +
          software).
        """
        ...

    @abstractmethod
    async def verify_bytes(
        self,
        payload: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        """
        Verify detached signatures over raw bytes.

        Parameters:
          signatures : sequence of ISignature mappings.
          require    : optional policy hints, e.g. {"min_signers": 1, "algs":
          ["Ed25519"]}

        Returns:
          True if the verification criteria are met, False otherwise.
        """
        ...


class IDigestSigning(ABC):
    """Provider capability for sign_digest, verify_digest. Encapsulates no provider state."""

    @abstractmethod
    async def sign_digest(
        self,
        key: ICryptoKeyRef,
        digest: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """Produce detached signatures over a pre-computed message digest."""
        ...

    @abstractmethod
    async def verify_digest(
        self,
        digest: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        """Verify detached signatures produced over a pre-computed digest."""
        ...


class IStreamSigning(ABC):
    """Provider capability for sign_stream, verify_stream. Encapsulates no provider state."""

    @abstractmethod
    async def sign_stream(
        self,
        key: ICryptoKeyRef,
        payload: ByteStream,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """
        Produce detached signatures over streaming byte payloads.

        Implementations MAY buffer the stream to reuse :meth:`sign_bytes`.
        """
        ...

    @abstractmethod
    async def verify_stream(
        self,
        payload: ByteStream,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool: ...


class IEnvelopeSigning(ABC):
    """Provider capability for canonicalize_envelope, sign_envelope, verify_envelope. Encapsulates no provider state."""

    @abstractmethod
    async def canonicalize_envelope(
        self,
        env: Envelope,
        *,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bytes:
        """
        Deterministically canonicalize an envelope to bytes prior to
        signing/verifying.

        Implementations MUST document the exact canonicalization performed for
        each
        'canon' token and ensure stable byte output for semantically identical
        envelopes.
        """
        ...

    @abstractmethod
    async def sign_envelope(
        self,
        key: ICryptoKeyRef,
        env: Envelope,
        *,
        alg: Alg | None = None,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """
        Produce one or more detached signatures over a canonicalized envelope.
        """
        ...

    @abstractmethod
    async def verify_envelope(
        self,
        env: Envelope,
        signatures: Sequence[ISignature],
        *,
        canon: Canon | None = None,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        """
        Verify detached signatures against the canonicalized envelope.

        'require' can express policy such as:
          {"min_signers": 2, "algs": ["Ed25519", "RSA-PSS-SHA256"], "kids":
          ["..."]}
        """
        ...


class ISigning(IByteSigning, IDigestSigning, IStreamSigning, IEnvelopeSigning):
    @abstractmethod
    def supports(self) -> Mapping[str, Iterable[str]]:
        """
        Return capability information.

        Keys (omit if unsupported):
          - "algs": iterable of signature algorithms (e.g., "Ed25519",
            "RSA-PSS-SHA256", "OpenPGP").
          - "canons": iterable of canonicalization identifiers (e.g., "json",
            "cbor", "json-c14n").
          - "signs": iterable describing supported signing surfaces. Expected
            tokens include
                • "bytes"    → :meth:`sign_bytes`
                • "digest"   → :meth:`sign_digest`
                • "envelope" → :meth:`sign_envelope`
                • "stream"   → :meth:`sign_stream`
          - "verifies": iterable describing supported verification surfaces
            using the
            same tokens as "signs".
          - "envelopes": iterable describing supported envelope shapes (e.g.,
            "mapping", "aead_ciphertext", "multi_recipient").
          - "features": optional iterable of flags, e.g.:
                • "multi"          → optimized for multi‑signature sets
                • "detached_only"  → only detached signatures (default)
                • "attest"         → can include attestation chains in
                ISignature["chain"]
        """
        ...
