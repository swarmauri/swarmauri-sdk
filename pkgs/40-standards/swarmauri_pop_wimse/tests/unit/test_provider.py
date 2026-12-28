import pytest
from swarmauri_pop_wimse import WimseVerifier

from swarmauri_pop_wimse import WimseSigner
from swarmauri_crypto_openssl.native import generate, signature
from swarmauri_poprecords_default import HttpParts, CnfBinding
from swarmauri_base.pop.enums import BindType
import base64
import hashlib
import json


class DemoReplay:
    def __init__(self):
        self.used = set()

    def seen(self, scope, key):
        return (scope, key) in self.used

    def mark(self, scope, key, ttl_s):
        self.used.add((scope, key))


def encode(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    provider = WimseVerifier()
    # Simulated input. Validate the WIT first in production.
    wit = "demo.wit.only"
    pub, priv = generate("ED25519")
    jwk = dict(crv="Ed25519", kty="OKP", x=encode(pub[-32:]))
    thumb = encode(
        hashlib.sha256(
            json.dumps(jwk, separators=(",", ":")).encode()
        ).digest()
    )
    cnf = CnfBinding(BindType.JKT, thumb)
    extras = {
        "validated_wit": wit,
        "confirmation_jwk": dict(jwk, alg="Ed25519"),
    }
    signer = WimseSigner(
        sign=lambda msg: signature("ED25519", priv, msg), wit=wit
    )
    url = "https://example.org/service"
    req = HttpParts(
        "GET",
        url,
        {
            "Authorization": signer.sign_request("GET", url),
            "Workload-Identity-Token": wit,
        },
    )
    replay = DemoReplay()
    await provider.verify_http(req, cnf, replay=replay, extras=extras)
    from swarmauri_base.pop.errors import PoPVerificationError
    from dataclasses import replace

    with pytest.raises(PoPVerificationError):
        await provider.verify_http(req, cnf, replay=replay, extras=extras)
    with pytest.raises(PoPVerificationError):
        await provider.verify_http(
            replace(req, url=url + "/other"),
            cnf,
            replay=DemoReplay(),
            extras=extras,
        )
    with pytest.raises(PoPVerificationError):
        await provider.verify_http(
            req,
            cnf,
            replay=DemoReplay(),
            extras=dict(extras, validated_wit="different"),
        )
    with pytest.raises(PoPVerificationError):
        await provider.verify_http(req, cnf, extras=extras)

    from unittest.mock import patch

    with patch.object(WimseVerifier, "_now", return_value=signer._now() + 150):
        with pytest.raises(PoPVerificationError):
            await provider.verify_http(
                req, cnf, replay=DemoReplay(), extras=extras
            )
    with pytest.raises(PoPVerificationError):
        await provider.verify_http(
            req,
            replace(cnf, value_b64u="wrong"),
            replay=DemoReplay(),
            extras=extras,
        )
    proof = req.headers["Authorization"]
    token = proof.split(" ", 1)[1]
    for prefix in ("wpt ", "WpT   ", "WPT  "):
        variant = replace(
            req, headers=dict(req.headers, Authorization=prefix + token)
        )
        await provider.verify_http(
            variant, cnf, replay=DemoReplay(), extras=extras
        )
        with pytest.raises(PoPVerificationError):
            await provider.verify_http(
                variant, cnf, replay=replay, extras=extras
            )
    for prefix in ("Bearer ", "WPT", "WPT\t", "WPT \t", " WPT "):
        variant = replace(
            req, headers=dict(req.headers, Authorization=prefix + token)
        )
        with pytest.raises(PoPVerificationError):
            await provider.verify_http(
                variant, cnf, replay=DemoReplay(), extras=extras
            )
    changed = proof.rsplit(".", 1)[0] + "." + encode(bytes(64))
    with pytest.raises(PoPVerificationError):
        await provider.verify_http(
            replace(req, headers=dict(req.headers, Authorization=changed)),
            cnf,
            replay=DemoReplay(),
            extras=extras,
        )
