"""Raw ML-KEM key material and provider selection."""

import secrets
from functools import cache
from cryptography.exceptions import UnsupportedAlgorithm as Unavailable
from cryptography.hazmat.primitives.asymmetric import mlkem
from swarmauri_base.crypto.enums import KeyType
from swarmauri_base.crypto.errors import UnsupportedAlgorithm
from swarmauri_base.key_providers.enums import KeyAlg
from .hybrid import generate_hybrid, import_hybrid

SIZES = {"ML-KEM-768": 1088, "ML-KEM-512": 768, "ML-KEM-1024": 1568}
KEY_ALGS = (*map(KeyAlg, SIZES), KeyAlg.X25519MLKEM768)


@cache
def backend(name):
    if name not in SIZES:
        raise UnsupportedAlgorithm(name)
    prefix = name.replace("-", "")
    try:
        private = getattr(mlkem, prefix + "PrivateKey")
        public = getattr(mlkem, prefix + "PublicKey")
        private.generate()
        return private, public
    except (AttributeError, Unavailable):
        try:
            from swarmauri_crypto_openssl import native

            if name in native.available_kems():
                return None, native
        except ImportError:
            pass
        raise UnsupportedAlgorithm(name) from None


def available():
    for name in SIZES:
        try:
            backend(name)
        except UnsupportedAlgorithm:
            continue
        yield KeyAlg(name)


def key_type(alg):
    return (
        KeyType.X25519_MLKEM768
        if alg == KeyAlg.X25519MLKEM768
        else KeyType.MLKEM
    )


def key_pair(alg, seed=None, public=None):
    if alg == KeyAlg.X25519MLKEM768:
        return (
            generate_hybrid() if seed is None else import_hybrid(seed, public)
        )
    if seed is None:
        seed = secrets.token_bytes(64)
    if not isinstance(seed, bytes) or len(seed) != 64:
        raise ValueError("Expected 64-byte ML-KEM seed")
    private, impl = backend(alg.value)
    raw = (
        private.from_seed_bytes(seed).public_key().public_bytes_raw()
        if private
        else impl.kem_public(alg.value, seed)
    )
    if public is not None and public != raw:
        raise ValueError("Mismatched ML-KEM public key")
    return raw, seed


def encapsulate(name, raw):
    private, impl = backend(name)
    if private:
        return impl.from_public_bytes(raw).encapsulate()
    return impl.kem(impl.kem_der(name, raw), alg=name)


def decapsulate(name, seed, ct):
    if not isinstance(ct, bytes) or len(ct) != SIZES[name]:
        raise ValueError("Invalid ML-KEM ciphertext length")
    private, impl = backend(name)
    if private:
        return private.from_seed_bytes(seed).decapsulate(ct)
    return impl.kem(impl.kem_der(name, seed, private=True), ct, alg=name)
