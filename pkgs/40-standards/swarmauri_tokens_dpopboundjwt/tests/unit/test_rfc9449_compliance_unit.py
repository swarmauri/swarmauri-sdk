"""Tests for RFC 9449 compliance of :class:`DPoPBoundJWTTokenService`."""

import base64
import hashlib
import time
from threading import Lock
from typing import Callable, Dict, Optional
from uuid import uuid4

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ed25519

from swarmauri_base.crypto.enums import ExportPolicy, JWAAlg, KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_core.key_providers.IKeyProvider import IKeyProvider

from swarmauri_tokens_dpopboundjwt import (
    DPoPBoundJWTTokenService,
    jwk_thumbprint_sha256,
)

RFC9449_SPEC = """
Section 4 of RFC 9449 states that a DPoP proof JWT MUST:
  * contain the JOSE header parameter "typ" with value "dpop+jwt";
  * include the claims "htm", "htu", "iat", and "jti";
  * be signed with the public key described by the "jwk" header
    parameter and the access token's "cnf.jkt" must match the
    JWK thumbprint of that key;
  * bind resource-server proofs to the presented access token using "ath";
  * be accepted only once through an atomic replay check.
"""


def _b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _ath(token: str) -> str:
    return _b64u(hashlib.sha256(token.encode("ascii")).digest())


def _new_replay_checker() -> Callable[[str], bool]:
    seen_jtis: set[str] = set()
    lock = Lock()

    def check_and_store(jti: str) -> bool:
        with lock:
            if jti in seen_jtis:
                return False
            seen_jtis.add(jti)
            return True

    return check_and_store


class StaticKeyProvider(IKeyProvider):
    """Minimal symmetric key provider for tests."""

    def __init__(self, secret: bytes) -> None:
        self._secret = secret

    def supports(self) -> Dict[str, list[str]]:
        return {"algs": [JWAAlg.HS256.value]}

    async def create_key(self, spec):
        raise NotImplementedError

    async def import_key(self, spec, material, *, public=None):
        raise NotImplementedError

    async def rotate_key(
        self, kid: str, *, spec_overrides: Optional[dict] = None
    ):
        raise NotImplementedError

    async def destroy_key(
        self, kid: str, version: Optional[int] = None
    ) -> bool:
        raise NotImplementedError

    async def get_key(
        self,
        kid: str,
        version: Optional[int] = None,
        *,
        include_secret: bool = False,
    ) -> ICryptoKeyRef:
        return CryptoKeyRef(
            kid=kid,
            version=1,
            key_type=KeyType.SYMMETRIC,
            uses=(KeyUse.SIGN,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            material=self._secret,
        )

    async def list_versions(self, kid: str):
        return (1,)

    async def get_public_jwk(
        self, kid: str, version: Optional[int] = None
    ) -> dict:
        return {"kty": "oct", "k": _b64u(self._secret)}

    async def jwks(self, *, prefix_kids: Optional[str] = None) -> dict:
        raise NotImplementedError

    async def random_bytes(self, n: int) -> bytes:
        raise NotImplementedError

    async def hkdf(
        self, ikm: bytes, *, salt: bytes, info: bytes, length: int
    ) -> bytes:
        raise NotImplementedError


async def _mint_token(
    ctx: Dict[str, object],
    *,
    enable_replay_check: bool = True,
) -> tuple[DPoPBoundJWTTokenService, str, dict]:
    provider = StaticKeyProvider(b"secret")
    svc = DPoPBoundJWTTokenService(
        provider,
        dpop_ctx_getter=lambda: ctx,
        replay_check=(_new_replay_checker() if enable_replay_check else None),
    )

    sk = ed25519.Ed25519PrivateKey.generate()
    pk = sk.public_key()
    pub = pk.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    jwk = {"kty": "OKP", "crv": "Ed25519", "x": _b64u(pub)}
    ctx["jwk"] = jwk
    token = await svc.mint({}, alg=JWAAlg.HS256)
    del ctx["jwk"]
    return svc, token, {"sk": sk, "jwk": jwk}


@pytest.mark.asyncio
async def test_valid_dpop_proof() -> None:
    """A well-formed DPoP proof passes verification."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    now = int(time.time())
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": now,
        "jti": str(uuid4()),
        "ath": _ath(token),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )
    out = await svc.verify(token)
    assert out["cnf"]["jkt"] == jwk_thumbprint_sha256(extras["jwk"])


@pytest.mark.asyncio
async def test_replayed_proof_raises() -> None:
    """The replay checker rejects a second use of the same proof JTI."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": int(time.time()),
        "jti": str(uuid4()),
        "ath": _ath(token),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )

    await svc.verify(token)
    with pytest.raises(ValueError, match="replay"):
        await svc.verify(token)


@pytest.mark.asyncio
async def test_missing_ath_raises() -> None:
    """Resource-server proofs without an ``ath`` claim are rejected."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": int(time.time()),
        "jti": str(uuid4()),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )

    with pytest.raises(ValueError, match="'ath'"):
        await svc.verify(token)


@pytest.mark.asyncio
async def test_other_token_ath_raises() -> None:
    """A proof cannot be substituted onto another token using the same key."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    ctx["jwk"] = extras["jwk"]
    other_token = await svc.mint({"sub": "other"}, alg=JWAAlg.HS256)
    del ctx["jwk"]
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": int(time.time()),
        "jti": str(uuid4()),
        "ath": _ath(token),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )

    with pytest.raises(ValueError, match="'ath'"):
        await svc.verify(other_token)


@pytest.mark.asyncio
async def test_missing_replay_checker_raises() -> None:
    """Protected verification fails closed without replay state."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx, enable_replay_check=False)
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": int(time.time()),
        "jti": str(uuid4()),
        "ath": _ath(token),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )

    with pytest.raises(ValueError, match="replay checker"):
        await svc.verify(token)


@pytest.mark.asyncio
async def test_missing_jti_raises() -> None:
    """Proofs without the required ``jti`` claim are rejected."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    now = int(time.time())
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": now,
        "ath": _ath(token),
    }  # missing jti
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "dpop+jwt"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )
    with pytest.raises(ValueError):
        await svc.verify(token)


@pytest.mark.asyncio
async def test_wrong_typ_raises() -> None:
    """Header ``typ`` other than ``dpop+jwt`` is invalid."""

    ctx: Dict[str, object] = {}
    svc, token, extras = await _mint_token(ctx)
    now = int(time.time())
    payload = {
        "htu": "https://api.example.com/resource",
        "htm": "GET",
        "iat": now,
        "jti": str(uuid4()),
        "ath": _ath(token),
    }
    proof = jwt.encode(
        payload,
        extras["sk"],
        algorithm="EdDSA",
        headers={"jwk": extras["jwk"], "typ": "JWT"},
    )
    ctx.update(
        {
            "proof": proof,
            "htm": "GET",
            "htu": "https://api.example.com/resource",
        }
    )
    with pytest.raises(ValueError):
        await svc.verify(token)


@pytest.mark.asyncio
async def test_enforcement_can_be_disabled() -> None:
    """DPoP verification can be disabled for non-DPoP flows."""

    provider = StaticKeyProvider(b"secret")
    svc = DPoPBoundJWTTokenService(provider, enforce_proof=False)
    token = await svc.mint({}, alg=JWAAlg.HS256)
    # No context or proof is required when enforcement is off
    out = await svc.verify(token)
    assert "iat" in out and "exp" in out
