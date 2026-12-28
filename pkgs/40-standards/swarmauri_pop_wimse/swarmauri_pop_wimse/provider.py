"""Ed25519 WPT profile of draft-ietf-wimse-wpt-02. Validate WIT upstream."""

import base64
import hashlib
import json
from threading import Lock
from urllib.parse import urlsplit
from typing import Literal
from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pop import PopSigningBase, PopVerifierBase
from swarmauri_base.pop.enums import BindType, Feature, PoPKind
from swarmauri_base.pop.errors import PoPVerificationError
from swarmauri_poprecords_default import PoPVerifyPolicy as VerifyPolicy
from swarmauri_crypto_openssl.native import signature

_LOCK = Lock()
_HEADER = {"alg": "Ed25519", "typ": "wpt+jwt"}


def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def digest(value):
    return b64(hashlib.sha256(value.encode("ascii")).digest())


def encode(value):
    return b64(
        json.dumps(value, separators=(",", ":"), sort_keys=True).encode()
    )


def decode(value):
    raw = base64.b64decode(
        value + "=" * (-len(value) % 4), altchars=b"-_", validate=True
    )
    if b64(raw) != value:
        raise ValueError("Invalid base64url")
    return raw


def audience(url):
    p = urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username is not None:
        raise ValueError("HTTPS target required")
    return p._replace(fragment="", query="", path=p.path or "/").geturl()


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Ambiguous JSON")
    return obj


@ComponentBase.register_type(PopSigningBase, "WimseSigner")
class WimseSigner(PopSigningBase):
    type: Literal["WimseSigner"] = "WimseSigner"
    _sign: object = PrivateAttr()
    _wit: str = PrivateAttr()

    def __init__(self, *, sign, wit):
        super().__init__(kind=PoPKind.WIMSE, header_name="Authorization")
        if not callable(sign) or not wit:
            raise ValueError("Signer and WIT required")
        self._sign = sign
        self._wit = wit

    def sign_request(
        self,
        method,
        url,
        *,
        kid=None,
        jti=None,
        ath_b64u=None,
        extra_claims=None,
    ):
        if kid or ath_b64u or extra_claims:
            raise ValueError("Unsupported WPT options")
        now = self._now()
        claims = {
            "aud": audience(url),
            "jti": jti or self._new_jti(),
            "iat": now,
            "exp": now + 60,
            "wth": digest(self._wit),
        }
        msg = encode(_HEADER) + "." + encode(claims)
        return "WPT " + msg + "." + b64(self._sign(msg.encode("ascii")))


@ComponentBase.register_type(PopVerifierBase, "WimseVerifier")
class WimseVerifier(PopVerifierBase):
    type: Literal["WimseVerifier"] = "WimseVerifier"

    def __init__(self):
        super().__init__(
            kind=PoPKind.WIMSE,
            header_name="Authorization",
            features=Feature.REPLAY,
            algorithms=("Ed25519",),
        )

    async def verify_http(
        self,
        req,
        cnf,
        *,
        policy=VerifyPolicy(),
        replay=None,
        keys=None,
        extras=None,
    ):
        try:
            self._check(req, cnf, policy, replay, extras or {})
        except (
            KeyError,
            TypeError,
            ValueError,
            AttributeError,
            RecursionError,
        ) as exc:
            raise PoPVerificationError("Invalid WIMSE proof") from exc

    def _check(self, req, cnf, policy, replay, extras):
        headers = unique([(k.lower(), v) for k, v in req.headers.items()])
        proof = headers["authorization"]
        wit = headers["workload-identity-token"]
        if len(proof) > 16384 or not wit or "txn-token" in headers:
            raise ValueError()
        # WPT draft-02 section 2 allows one or more ASCII spaces.
        scheme, _, token = proof.partition(" ")
        if scheme.lower() != "wpt" or not token:
            raise ValueError()
        # Supplied by the relying party only after validating this exact WIT.
        if extras["validated_wit"] != wit:
            raise ValueError()
        jwk = extras["confirmation_jwk"]
        x = jwk["x"]
        thumb = digest(
            json.dumps(
                {"crv": "Ed25519", "kty": "OKP", "x": x}, separators=(",", ":")
            )
        )
        if (
            (jwk["kty"], jwk["crv"], jwk["alg"])
            != ("OKP", "Ed25519", "Ed25519")
            or cnf.bind_type != BindType.JKT
            or cnf.value_b64u != thumb
        ):
            raise ValueError()
        if (
            (policy.alg_allow and "Ed25519" not in policy.alg_allow)
            or policy.require_ath
            or (policy.htu_exact and audience(req.url) != req.url)
            or policy.require_bind not in (None, BindType.JKT)
        ):
            raise ValueError()
        h, p, s = token.lstrip(" ").split(".")
        header = json.loads(decode(h).decode(), object_pairs_hook=unique)
        if header != _HEADER:
            raise ValueError()
        key = decode(x)
        if len(key) != 32 or not signature(
            "ED25519",
            bytes.fromhex("302a300506032b6570032100") + key,
            (h + "." + p).encode(),
            decode(s),
        ):
            raise ValueError()
        claims = json.loads(decode(p).decode(), object_pairs_hook=unique)
        if not isinstance(claims, dict) or set(claims) - {
            "aud",
            "iat",
            "exp",
            "jti",
            "wth",
        }:
            raise ValueError()
        if claims["wth"] != digest(wit) or claims["aud"] != audience(req.url):
            raise ValueError()
        now = self._now()
        exp = claims["exp"]
        issued = claims.get("iat", now)
        if (
            type(exp) is not int
            or type(issued) is not int
            or not now < exp <= now + 120
            or not exp - 120 <= issued <= now + min(30, policy.max_skew_s)
        ):
            raise ValueError()
        jti = claims["jti"]
        if not isinstance(jti, str) or not jti or replay is None:
            raise ValueError()
        scope = "wpt:" + thumb
        with _LOCK:
            if replay.seen(scope, jti):
                raise ValueError()
            replay.mark(scope, jti, exp - now)
