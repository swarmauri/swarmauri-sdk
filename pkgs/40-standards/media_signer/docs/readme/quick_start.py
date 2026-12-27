import asyncio
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from MediaSigner import MediaSigner


async def main() -> None:
    private_key = Ed25519PrivateKey.generate()
    payload = b"example payload"
    signatures = await MediaSigner().sign_bytes(
        "JWSSigner",
        key={
            "kind": "raw_ed25519_sk",
            "bytes": private_key.private_bytes_raw(),
        },
        payload=payload,
        alg="EdDSA",
    )
    Path("payload.bin").write_bytes(payload)
    Path("payload.jws").write_bytes(signatures[0].artifact)
    Path("public.key").write_bytes(private_key.public_key().public_bytes_raw())
    print("Wrote payload.bin, payload.jws, and public.key")


if __name__ == "__main__":
    asyncio.run(main())
