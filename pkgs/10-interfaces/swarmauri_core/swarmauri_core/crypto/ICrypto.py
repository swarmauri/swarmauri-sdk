# swarmauri_core/crypto/ICrypto.py
"""
ICrypto: Single-recipient cryptography provider interface.

Scope
-----
- Symmetric AEAD over arbitrary plaintext using a DEK (encrypt/decrypt).
- Key wrap/unwrap of DEKs under KEKs (HSM/PKCS#11/OpenPGP/RSA-OAEP/etc).
- Public-key sealing/unsealing (sealed-box/PGP message/RSA-OAEP-seal).

Intentionally out of scope
--------------------------
- Multi-Recipient Encryption (MRE): use swarmauri_core.mre_crypto.IMreCrypto.
- Signing/verification (single or multi-signer): use signing plugins
  (e.g., swarmauri_core.signing.IEnvelopeSign).

Capability discovery
--------------------
Implementations advertise supported algorithms via ``supports()``, using
keys for any operation they handle.  Providers MAY separate advertise
algorithms by direction (e.g., ``encrypt`` vs ``decrypt``) when they only
support one side.

Example capability map::

  {
    "encrypt": ("AES-256-GCM", "XCHACHA20-POLY1305"),
    "decrypt": ("AES-256-GCM",),
    "wrap": ("AES-KW", "RSA-OAEP-SHA256", "OpenPGP"),
    "unwrap": ("AES-KW", "RSA-OAEP-SHA256", "OpenPGP"),
    "seal": ("OpenPGP-SEAL", "X25519-SEALEDBOX"),
    "unseal": ("OpenPGP-SEAL", "X25519-SEALEDBOX"),
  }

Notes
-----
- AEAD nonces must obey each algorithm's requirements (e.g., 12 bytes for
  AES-GCM).
- Providers may enforce the export and usage policies on a key.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from .IAEADCiphertext import IAEADCiphertext
from .ICryptoKeyRef import ICryptoKeyRef
from .IWrappedKey import IWrappedKey
from .types import Alg


class IEncryption(ABC):
    """Provider capability for encrypt, decrypt. Encapsulates no provider state."""

    @abstractmethod
    async def encrypt(
        self,
        key: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Alg | None = None,
        aad: bytes | None = None,
        nonce: bytes | None = None,
    ) -> IAEADCiphertext:
        """
        AEAD-encrypt 'pt' with the provided DEK 'key'.

        Parameters:
          key   : DEK reference for 'alg'.
          pt    : plaintext bytes.
          alg   : AEAD algorithm identifier; if None, provider chooses a
          default.
          aad   : optional additional authenticated data; not encrypted, but
          bound.
          nonce : algorithm-specific nonce/IV; provider MAY generate if None.

        Returns:
          IAEADCiphertext: (kid, version, alg, nonce, ct, tag[, aad])
        """
        ...

    @abstractmethod
    async def decrypt(
        self,
        key: ICryptoKeyRef,
        ct: IAEADCiphertext,
        *,
        aad: bytes | None = None,
    ) -> bytes:
        """
        AEAD-decrypt 'ct' with the DEK 'key'. If 'aad' is provided, it must
        match the value supplied during encryption.

        Raises on authentication failure.
        """
        ...


class IKeyWrapping(ABC):
    """Provider capability for wrap, unwrap. Encapsulates no provider state."""

    @abstractmethod
    async def wrap(
        self,
        kek: ICryptoKeyRef,
        *,
        dek: bytes | None = None,
        wrap_alg: Alg | None = None,
        nonce: bytes | None = None,
        aad: bytes | None = None,
    ) -> IWrappedKey:
        """
        Protect a DEK under a KEK.

        Parameters:
          kek      : ICryptoKeyRef for the key-encryption key (KEK).
          dek      : raw DEK bytes to wrap. If None, provider MAY generate a
          new DEK.
          wrap_alg : wrapping algorithm identifier; provider MAY default if
          None.
          nonce    : optional per-wrap nonce/IV (algorithm-specific).
          aad      : optional additional authenticated data bound to the wrap.

        Returns:
          IWrappedKey: opaque blob + metadata to later recover the DEK.

        Notes:
          - Providers SHOULD honor ExportPolicy/KeyUse from both KEK and DEK
            KeyRefs.
          - Some HSM-backed providers may encode handles/labels rather than raw
            bytes.
        """
        ...

    @abstractmethod
    async def unwrap(
        self,
        kek: ICryptoKeyRef,
        wrapped: IWrappedKey,
        *,
        aad: bytes | None = None,
    ) -> bytes:
        """
        Recover a DEK from 'wrapped' using KEK 'kek'.

        Parameters:
          aad : optional additional authenticated data to validate.

        Returns:
          bytes: the raw DEK.

        Notes:
          - HSM-backed providers may refuse export and instead return a handle;
            such providers SHOULD document their behavior or expose a separate
            decrypt() that accepts handles, not bytes.
        """
        ...


class ISealing(ABC):
    """Provider capability for seal, unseal. Encapsulates no provider state."""

    @abstractmethod
    async def seal(
        self,
        recipient: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        """
        Public-key 'sealed' encryption to 'recipient' without caller-managed
        DEKs.
        Example algs: "OpenPGP-SEAL", "X25519-SEALEDBOX",
        "RSA-OAEP-SHA256-SEAL".

        Returns:
          bytes: sealed ciphertext.

        Notes:
          - Sealed primitives typically do not bind external AAD. If you need
            authenticated metadata, prefer AEAD or wrap a CEK with AEAD
            outside.
        """
        ...

    @abstractmethod
    async def unseal(
        self,
        recipient_priv: ICryptoKeyRef,
        sealed: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        """
        Decrypt 'sealed' bytes addressed to 'recipient_priv'.

        Returns:
          bytes: plaintext.

        Raises on authentication/decryption failure.
        """
        ...


class IKeyEncapsulation(ABC):
    """Provider capability for encaps, decaps. Encapsulates no provider state."""

    @abstractmethod
    async def encaps(
        self,
        recipient: ICryptoKeyRef,
        *,
        alg: Alg | None = None,
    ) -> tuple[bytes, bytes]:
        """
        Perform a key encapsulation for 'recipient'.

        Returns:
          Tuple[bytes, bytes]: (shared_secret, encapsulated_key) pair.

        Notes:
          - Shared secret bytes are suitable for direct KDF input.
          - Encapsulated key MUST be provided to :meth:`decaps` for recovery.
        """
        ...

    @abstractmethod
    async def decaps(
        self,
        recipient_priv: ICryptoKeyRef,
        encapsulated_key: bytes,
        *,
        alg: Alg | None = None,
    ) -> bytes:
        """
        Recover the shared secret from 'encapsulated_key' using
        'recipient_priv'.

        Returns:
          bytes: shared secret produced by the encapsulation mechanism.

        Raises on authentication/decryption failure.
        """
        ...


class ICrypto(IEncryption, IKeyWrapping, ISealing, IKeyEncapsulation):
    @abstractmethod
    def supports(self) -> dict[str, Iterable[Alg]]:
        """
        Return a capability map describing supported algorithms.

        Expected keys (all optional; omit if unsupported):
          - "encrypt" / "decrypt": AEAD algorithms for each direction
          - "wrap" / "unwrap": key-wrapping algorithms
          - "seal" / "unseal": sealed-box style algorithms
          - "encaps" / "decaps": key-encapsulation mechanism algorithms

        Example::

            return {
                "encrypt": ("AES-256-GCM", "XCHACHA20-POLY1305"),
                "decrypt": ("AES-256-GCM",),
                "wrap": ("AES-KW", "RSA-OAEP-SHA256"),
                "unwrap": ("AES-KW", "RSA-OAEP-SHA256"),
                "seal": ("X25519-SEALEDBOX",),
                "unseal": ("X25519-SEALEDBOX",),
                "encaps": ("ML-KEM-768",),
                "decaps": ("ML-KEM-768",),
            }
        """
        ...
