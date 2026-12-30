import pytest
import numpy as np
from PIL import Image
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_watermark_neural import (
    NeuralWatermark,
    embed_signed,
    verify_signed,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("length,parity", [(1, 4), (6, 4), (12, 8), (16, 8)])
def test_profiles(length, parity):
    codec = NeuralWatermark(payload_bytes=length, parity_bytes=parity)
    image = Image.fromarray(
        np.random.default_rng(42).integers(
            20, 230, (384, 512, 3), dtype=np.uint8
        )
    )
    expected = bytes(range(length))
    marked = codec.embed(image, expected)
    assert codec.extract(marked) == expected
    for method in [Image.Transpose.ROTATE_90, Image.Transpose.FLIP_LEFT_RIGHT]:
        assert codec.extract(marked.transpose(method)) == expected
    assert codec.extract(image) is None


@pytest.mark.parametrize("parity", [4, 8])
def test_correct_symbol_errors(parity):
    codec = NeuralWatermark(parity_bytes=parity)
    frame = bytearray(codec._pack(b"sample"))
    for i in range(parity // 2):
        frame[5 + i] ^= 0xFF
    scores = (
        np.unpackbits(np.frombuffer(frame, dtype=np.uint8)).astype(float) * 2
        - 1
    )
    assert codec._unpack(scores) == b"sample"


def test_adaptation():
    src = Image.new("RGB", (256, 256), "gray")

    def distance(adaptive):
        out = NeuralWatermark(adaptive=adaptive).embed(src, b"sample")
        return np.abs(np.asarray(out, dtype=float) - 128).mean()

    assert distance(True) < distance(False)
    for config in (
        {"strength": 0},
        {"payload_bytes": 17},
        {"parity_bytes": 6},
    ):
        with pytest.raises(ValueError):
            NeuralWatermark(**config)


def test_provenance():
    codec = NeuralWatermark()
    key = Ed25519PrivateKey.generate()
    image = Image.new("RGB", (320, 320), "gray")
    marked, record = embed_signed(
        codec, image, b"sample", issuer="example", key=key
    )
    clean = Image.frombytes("RGB", marked.size, marked.tobytes())

    def verify(data=record, issuer="example", public=key.public_key()):
        return verify_signed(codec, clean, data, issuer=issuer, key=public)

    assert verify()
    assert not verify(public=Ed25519PrivateKey.generate().public_key())
    assert not verify(issuer="other")
    assert not verify(record.replace(b"example", b"other"))
    assert not verify(b"{}")
    clean.putpixel((0, 0), (0, 0, 0))
    assert codec.extract(clean) == b"sample"
    assert not verify()


def test_reject_legacy():
    with pytest.raises(ValueError):
        NeuralWatermark(legacy_crc16=True)
