import asyncio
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


async def main():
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


asyncio.run(main())
