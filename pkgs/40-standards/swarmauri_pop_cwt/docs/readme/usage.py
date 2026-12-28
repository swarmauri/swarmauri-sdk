import asyncio

from cose.algorithms import EdDSA
from cose.keys import OKPKey
from cose.keys.curves import Ed25519
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_pop_cwt import CwtPoPSigner, CwtPoPVerifier
from swarmauri_poprecords_default import HttpParts, PoPVerifyPolicy

key = Ed25519PrivateKey.generate()
public_key = OKPKey(crv=Ed25519, x=key.public_key().public_bytes_raw())
private_key = OKPKey(crv=Ed25519, x=public_key.x, d=key.private_bytes_raw())

signer = CwtPoPSigner(
    private_key=private_key,
    public_key=public_key,
    algorithm=EdDSA,
)

cwp_header = signer.sign_request("GET", "https://api.example.com/resource")
request = HttpParts(
    "GET", "https://api.example.com/resource", {"CWP": cwp_header}
)
verifier = CwtPoPVerifier()
asyncio.run(
    verifier.verify_http(
        request,
        signer.cnf_binding(),
        policy=PoPVerifyPolicy(alg_allow=("EdDSA",)),
        extras={"public_cose_key": public_key},
    )
)
