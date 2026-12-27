import asyncio
import json
import time

from cryptography.hazmat.primitives.asymmetric import rsa
from jwt import algorithms
import jwt
import pytest

from swarmauri_tokens_remoteoidc import RemoteOIDCTokenService


def _create_service(tmp_path, extra_claims=None):
    sk = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pk = sk.public_key()
    jwk = json.loads(algorithms.RSAAlgorithm.to_jwk(pk))
    jwk["kid"] = "kid1"
    jwk["use"] = "sig"
    jwks_path = tmp_path / "issuer keys #1.json"
    jwks_path.write_text(json.dumps({"keys": [jwk]}))
    service = RemoteOIDCTokenService(
        "https://example.com", jwks_url=jwks_path.as_uri()
    )
    claims = {
        "iss": "https://example.com",
        "sub": "123",
        "aud": "test",
        "exp": int(time.time()) + 300,
        "iat": int(time.time()),
    }
    if extra_claims:
        claims.update(extra_claims)
    token = jwt.encode(
        claims,
        sk,
        algorithm="RS256",
        headers={"kid": "kid1"},
    )
    return service, token


def test_rfc7519_jwt_claims(tmp_path):
    service, token = _create_service(tmp_path)
    claims = asyncio.run(service.verify(token, audience="test"))
    assert claims["sub"] == "123"


def test_max_age_requires_auth_time(tmp_path):
    service, token = _create_service(tmp_path)

    with pytest.raises(
        jwt.InvalidTokenError, match="auth_time must be an integer"
    ):
        asyncio.run(service.verify(token, audience="test", max_age_s=300))


@pytest.mark.parametrize("auth_time", [None, "0", 1.5, True])
def test_max_age_rejects_malformed_auth_time(tmp_path, auth_time):
    service, token = _create_service(tmp_path, {"auth_time": auth_time})

    with pytest.raises(
        jwt.InvalidTokenError, match="auth_time must be an integer"
    ):
        asyncio.run(service.verify(token, audience="test", max_age_s=300))


def test_max_age_rejects_future_auth_time(tmp_path):
    service, token = _create_service(
        tmp_path, {"auth_time": int(time.time()) + 300}
    )

    with pytest.raises(
        jwt.InvalidTokenError, match="auth_time is in the future"
    ):
        asyncio.run(
            service.verify(token, audience="test", max_age_s=300, leeway_s=0)
        )


def test_max_age_rejects_old_auth_time(tmp_path):
    service, token = _create_service(
        tmp_path, {"auth_time": int(time.time()) - 301}
    )

    with pytest.raises(jwt.ExpiredSignatureError, match="max_age exceeded"):
        asyncio.run(
            service.verify(token, audience="test", max_age_s=300, leeway_s=0)
        )


def test_max_age_accepts_recent_auth_time(tmp_path):
    service, token = _create_service(tmp_path, {"auth_time": int(time.time())})

    claims = asyncio.run(service.verify(token, audience="test", max_age_s=300))

    assert claims["sub"] == "123"
