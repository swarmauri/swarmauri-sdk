import base64
import json

import pytest

from swarmauri_tokens_composite import CompositeTokenService


class DummyService:
    def __init__(
        self,
        name: str,
        formats,
        algs,
        fail=False,
        service_type="JWTTokenService",
    ):
        self.name = name
        self.type = service_type
        self._formats = formats
        self._algs = algs
        self.fail = fail
        self.verify_calls = 0

    def supports(self):
        return {"formats": self._formats, "algs": self._algs}

    async def mint(
        self, claims, *, alg, **kwargs
    ):  # pragma: no cover - unused
        return f"{self.name}:{alg}"

    async def verify(self, token, **kwargs):
        self.verify_calls += 1
        if self.fail:
            raise ValueError("fail")
        return {"token": token, "service": self.name}

    async def jwks(self):  # pragma: no cover - unused
        return {"keys": []}


def _jwt_with_cnf(cnf):
    def encode(value):
        data = json.dumps(value, separators=(",", ":")).encode("utf-8")
        return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")

    return f"{encode({'alg': 'HS256'})}.{encode({'cnf': cnf})}.signature"


@pytest.mark.test
@pytest.mark.acceptance
@pytest.mark.asyncio
async def test_verify_fallback():
    failing = DummyService("bad", ["JWT"], ["HS256"], fail=True)
    good = DummyService("good", ["JWT"], ["HS256"])
    comp = CompositeTokenService([failing, good])
    res = await comp.verify("opaque-token")
    assert res["service"] == "good"


@pytest.mark.test
@pytest.mark.acceptance
@pytest.mark.asyncio
@pytest.mark.parametrize("purpose", ["public", "local"])
@pytest.mark.parametrize("suffix", ["", ".Zm9vdGVy"])
async def test_verify_paseto_routes_before_jwt(purpose, suffix):
    bearer = DummyService("bearer", ["JWT"], ["HS256"])
    paseto = DummyService(
        "paseto",
        ["PASETO"],
        ["v4.public", "v4.local"],
        service_type="PasetoV4TokenService",
    )
    comp = CompositeTokenService([bearer, paseto])
    token = f"v4.{purpose}.cGF5bG9hZA{suffix}"

    result = await comp.verify(token)
    assert result == {"token": token, "service": "paseto"}
    assert bearer.verify_calls == 0


@pytest.mark.test
@pytest.mark.acceptance
@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("cnf", "service_type"),
    [
        ({"jkt": "thumbprint"}, "DPoPBoundJWTTokenService"),
        ({"x5t#S256": "thumbprint"}, "TlsBoundJWTTokenService"),
    ],
)
async def test_verify_proof_bound_token_does_not_fallback(cnf, service_type):
    bound = DummyService(
        "bound",
        ["JWT"],
        ["HS256"],
        fail=True,
        service_type=service_type,
    )
    bearer = DummyService("bearer", ["JWT"], ["HS256"])
    comp = CompositeTokenService([bearer, bound])

    with pytest.raises(ValueError, match="fail"):
        await comp.verify(_jwt_with_cnf(cnf))

    assert bound.verify_calls == 1
    assert bearer.verify_calls == 0


@pytest.mark.test
@pytest.mark.acceptance
@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("cnf", "service_type"),
    [
        ({"jkt": "thumbprint"}, "DPoPBoundJWTTokenService"),
        ({"x5t#S256": "thumbprint"}, "TlsBoundJWTTokenService"),
    ],
)
async def test_verify_proof_bound_token_succeeds(cnf, service_type):
    bound = DummyService(
        "bound", ["JWT"], ["HS256"], service_type=service_type
    )
    bearer = DummyService("bearer", ["JWT"], ["HS256"])
    comp = CompositeTokenService([bearer, bound])

    result = await comp.verify(_jwt_with_cnf(cnf))

    assert result["service"] == "bound"
    assert bound.verify_calls == 1
    assert bearer.verify_calls == 0


@pytest.mark.test
@pytest.mark.acceptance
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "cnf",
    [
        {"jkt": "thumbprint"},
        {"x5t#S256": "thumbprint"},
    ],
)
async def test_verify_proof_bound_token_requires_bound_service(cnf):
    bearer = DummyService("bearer", ["JWT"], ["HS256"])
    comp = CompositeTokenService([bearer])

    with pytest.raises(ValueError, match="requires a registered"):
        await comp.verify(_jwt_with_cnf(cnf))

    assert bearer.verify_calls == 0


@pytest.mark.test
@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "token",
    [
        "a.b.c",
        _jwt_with_cnf(None),
        _jwt_with_cnf({}),
        _jwt_with_cnf({"jkt": "proof", "x5t#S256": "cert"}),
    ],
)
async def test_invalid_binding_cannot_select_bearer(token):
    comp = CompositeTokenService([DummyService("bearer", ["JWT"], ["HS256"])])
    with pytest.raises(ValueError):
        await comp.verify(token)
