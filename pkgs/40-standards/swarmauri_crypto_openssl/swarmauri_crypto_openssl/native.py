"""Typed OpenSSL EVP calls. Load the platform library lazily on first use."""

import ctypes as c
import ctypes.util
import sys
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

P, INT, Z = c.c_void_p, c.c_int, c.c_size_t
B = c.create_string_buffer
ref = c.byref


@lru_cache
def library():
    if sys.platform == "win32":
        paths = [
            p
            for p in (Path(sys.base_prefix) / "DLLs").glob("libcrypto-3*.dll")
        ]
        if len(paths) != 1:
            raise RuntimeError("Require a unique OpenSSL 3 DLL in Python DLLs")
        lib = c.CDLL(str(paths[0]))
    else:
        name = ctypes.util.find_library("crypto")
        if not name:
            raise RuntimeError("OpenSSL libcrypto is required")
        lib = c.CDLL(name)
    lib.OpenSSL_version_num.restype = c.c_ulong
    if lib.OpenSSL_version_num() >> 28 != 3:
        raise RuntimeError("Requires OpenSSL 3")
    return lib


@lru_cache
def fn(name, restype, *args):
    return c.CFUNCTYPE(restype, *args)((name, library()))


def ok(status):
    if not status:
        raise ValueError("OpenSSL operation failed")
    return status


@contextmanager
def managed(ptr, free):
    try:
        yield ok(ptr)
    finally:
        if ptr:
            fn(free, None, P)(ptr)


def aead(name, key, nonce, data, aad=b"", tag=None):
    if name not in ("AES-256-GCM", "ChaCha20-Poly1305"):
        raise ValueError("unsupported cipher")
    if (
        not all(isinstance(x, bytes) for x in (key, nonce, data, aad))
        or len(key) != 32
        or len(nonce) != 12
    ):
        raise ValueError("Expected bytes, 32-byte key and 12-byte nonce")
    if tag is not None and (not isinstance(tag, bytes) or len(tag) != 16):
        raise ValueError("invalid tag")
    if max(len(data), len(aad)) >= 2**31 - 32:
        raise ValueError("input too large")
    cipher = fn("EVP_get_cipherbyname", P, P)(name.encode())
    with managed(fn("EVP_CIPHER_CTX_new", P)(), "EVP_CIPHER_CTX_free") as ctx:
        ok(
            fn("EVP_CipherInit_ex", INT, P, P, P, P, P, INT)(
                ctx, ok(cipher), None, key, nonce, tag is None
            )
            == 1
        )
        n = INT()
        out = B(len(data) + 32)
        update = fn("EVP_CipherUpdate", INT, P, P, P, P, INT)
        if aad:
            ok(update(ctx, None, ref(n), aad, len(aad)) == 1)
        ok(update(ctx, out, ref(n), data, len(data)) == 1)
        size = n.value
        ctrl = fn("EVP_CIPHER_CTX_ctrl", INT, P, INT, INT, P)
        if tag is not None:
            ok(ctrl(ctx, 0x11, 16, tag) == 1)
        ok(
            fn("EVP_CipherFinal_ex", INT, P, P, P)(ctx, ref(out, size), ref(n))
            == 1
        )
        result = out.raw[: size + n.value]
        if tag is not None:
            return result
        mac = B(16)
        ok(ctrl(ctx, 0x10, 16, mac) == 1)
        return result, mac.raw


@contextmanager
def parsed(der, alg, private=False):
    if not isinstance(der, bytes) or not 0 < len(der) <= 65536:
        raise ValueError("invalid DER")
    raw = B(der)
    cursor = P(c.addressof(raw))
    decode = "d2i_AutoPrivateKey" if private else "d2i_PUBKEY"
    with managed(
        fn(decode, P, P, P, c.c_long)(None, ref(cursor), len(der)),
        "EVP_PKEY_free",
    ) as key:
        ok(cursor.value == c.addressof(raw) + len(der))
        ok(fn("EVP_PKEY_is_a", INT, P, P)(key, alg.encode()) == 1)
        yield key


def generate(alg):
    with managed(
        fn("EVP_PKEY_CTX_new_from_name", P, P, P, P)(None, alg.encode(), None),
        "EVP_PKEY_CTX_free",
    ) as ctx:
        ok(fn("EVP_PKEY_keygen_init", INT, P)(ctx) > 0)
        ptr = P()
        ok(fn("EVP_PKEY_keygen", INT, P, P)(ctx, ref(ptr)) > 0)
        with managed(ptr, "EVP_PKEY_free") as key:

            def encode(name):
                dump = fn(name, INT, P, P)
                length = dump(key, None)
                ok(length > 0)
                data = B(length)
                cursor = P(c.addressof(data))
                ok(dump(key, ref(cursor)) == length)
                return data.raw

            return encode("i2d_PUBKEY"), encode("i2d_PrivateKey")


def signature(alg, der, msg, sig=None):
    if not isinstance(msg, bytes) or (
        sig is not None and not isinstance(sig, bytes)
    ):
        raise ValueError("bytes required")
    with (
        parsed(der, alg, sig is None) as key,
        managed(fn("EVP_MD_CTX_new", P)(), "EVP_MD_CTX_free") as ctx,
    ):
        op = "EVP_DigestSign" if sig is None else "EVP_DigestVerify"
        ok(
            fn(op + "Init", INT, P, P, P, P, P)(ctx, None, None, None, key)
            == 1
        )
        if sig is not None:
            return (
                fn(op, INT, P, P, Z, P, Z)(ctx, sig, len(sig), msg, len(msg))
                == 1
            )
        size = Z()
        sign = fn(op, INT, P, P, P, P, Z)
        ok(sign(ctx, None, ref(size), msg, len(msg)) == 1)
        buf = B(size.value)
        ok(sign(ctx, buf, ref(size), msg, len(msg)) == 1)
        return buf.raw[: size.value]


KEM_SIZES = {
    "ML-KEM-512": (800, 768),
    "ML-KEM-768": (1184, 1088),
    "ML-KEM-1024": (1568, 1568),
}


def kem_der(alg, raw, *, private=False):
    """Encode a FIPS 203 public key or 64-byte seed as SPKI or PKCS#8."""
    size, _ = KEM_SIZES[alg]
    if not isinstance(raw, bytes) or len(raw) != (64 if private else size):
        raise ValueError("Invalid ML-KEM key length")
    oid = bytes.fromhex("300b06096086480165030404") + bytes(
        [{"ML-KEM-512": 1, "ML-KEM-768": 2, "ML-KEM-1024": 3}[alg]]
    )
    if private:
        return (
            bytes.fromhex("3054020100") + oid + bytes.fromhex("04428040") + raw
        )
    return (
        bytes.fromhex("3082")
        + (size + 18).to_bytes(2, "big")
        + oid
        + bytes.fromhex("0382")
        + (size + 1).to_bytes(2, "big")
        + bytes(1)
        + raw
    )


def kem_public(alg, seed):
    size, _ = KEM_SIZES[alg]
    der = public_der(alg, kem_der(alg, seed, private=True))
    if kem_der(alg, der[-size:]) != der:
        raise ValueError("Unexpected public key encoding")
    return der[-size:]


@lru_cache
def available_kems():
    import secrets

    result = []
    for alg in KEM_SIZES:
        try:
            seed = secrets.token_bytes(64)
            public = kem_public(alg, seed)
            secret, ct = kem(kem_der(alg, public), alg=alg)
            if kem(kem_der(alg, seed, private=True), ct, alg=alg) == secret:
                result.append(alg)
        except (ValueError, RuntimeError, OSError, AttributeError):
            continue
    return tuple(result)


def kem(der, ct=None, *, alg="ML-KEM-768"):
    _, length = KEM_SIZES[alg]
    with (
        parsed(der, alg, ct is not None) as key,
        managed(
            fn("EVP_PKEY_CTX_new", P, P, P)(key, None), "EVP_PKEY_CTX_free"
        ) as ctx,
    ):
        ss = B(32)
        n = Z(32)
        if ct is None:
            ciphertext = B(length)
            m = Z(length)
            ok(fn("EVP_PKEY_encapsulate_init", INT, P, P)(ctx, None) > 0)
            ok(
                fn("EVP_PKEY_encapsulate", INT, P, P, P, P, P)(
                    ctx, ciphertext, ref(m), ss, ref(n)
                )
                > 0
            )
            ok((n.value, m.value) == (32, length))
            return ss.raw, ciphertext.raw
        if not isinstance(ct, bytes) or len(ct) != length:
            raise ValueError("invalid encapsulation")
        ok(fn("EVP_PKEY_decapsulate_init", INT, P, P)(ctx, None) > 0)
        ok(
            fn("EVP_PKEY_decapsulate", INT, P, P, P, P, Z)(
                ctx, ss, ref(n), ct, len(ct)
            )
            > 0
        )
        ok(n.value == 32)
        return ss.raw


def agree(private, public):
    with (
        parsed(private, "X25519", True) as key,
        parsed(public, "X25519") as peer,
        managed(
            fn("EVP_PKEY_CTX_new", P, P, P)(key, None), "EVP_PKEY_CTX_free"
        ) as ctx,
    ):
        ok(fn("EVP_PKEY_derive_init", INT, P)(ctx) > 0)
        ok(fn("EVP_PKEY_derive_set_peer", INT, P, P)(ctx, peer) > 0)
        out = B(32)
        n = Z(32)
        ok(fn("EVP_PKEY_derive", INT, P, P, P)(ctx, out, ref(n)) > 0)
        ok(n.value == 32)
        return out.raw


def public_der(alg, private):
    """Export the SubjectPublicKeyInfo for a DER private key."""
    with parsed(private, alg, True) as key:
        dump = fn("i2d_PUBKEY", INT, P, P)
        size = dump(key, None)
        ok(size > 0)
        data = B(size)
        cursor = P(c.addressof(data))
        ok(dump(key, ref(cursor)) == size)
        return data.raw
