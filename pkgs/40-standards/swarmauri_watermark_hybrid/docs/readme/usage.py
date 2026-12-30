from PIL import Image
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_watermark_hybrid import (
    HybridWatermark,
    embed_signed,
    verify_signed,
)

codec = HybridWatermark(payload_bytes=8, parity_bytes=8)
key = Ed25519PrivateKey.generate()
image = Image.new("RGB", (512, 512), "gray")
marked, record = embed_signed(
    codec, image, b"asset001", issuer="demo", key=key
)
print(
    verify_signed(codec, marked, record, issuer="demo", key=key.public_key())
)
