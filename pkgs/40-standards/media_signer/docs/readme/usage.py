import asyncio
from pathlib import Path
from sys import argv

from swarmauri_standard.records.signing import Signature

from MediaSigner import MediaVerifier


async def verify(payload: Path, token: Path, public_key: Path) -> bool:
    signature = Signature(
        kid=None,
        version=None,
        format="jws-compact",
        mode="attached",
        alg="EdDSA",
        artifact=token.read_bytes(),
        meta={"payload_kind": "bytes"},
    )
    return await MediaVerifier().verify_bytes(
        "JWSSigner",
        payload.read_bytes(),
        [signature],
        opts={
            "ed_pubkeys": [public_key.read_bytes()],
            "alg_allowlist": ["EdDSA"],
        },
    )


if __name__ == "__main__":
    valid = asyncio.run(verify(*map(Path, argv[1:])))
    print(valid)
    raise SystemExit(0 if valid else 1)
