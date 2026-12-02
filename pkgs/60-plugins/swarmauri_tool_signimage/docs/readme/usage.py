import asyncio
from pathlib import Path
from sys import argv

from MediaSigner import MediaSigner
from swarmauri_tool_signimage import verify_image_signature


if __name__ == "__main__":
    image, signature, trusted_public_key = map(Path, argv[1:])
    valid = asyncio.run(
        verify_image_signature(
            image.read_bytes(),
            signature.read_bytes(),
            signer=MediaSigner(),
            algorithm="EdDSA",
            verify_options={"ed_pubkeys": [trusted_public_key.read_bytes()]},
        )
    )
    print(valid)
    raise SystemExit(0 if valid else 1)
