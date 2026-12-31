from binascii import crc_hqx
from unittest.mock import patch

import pytest
from PIL import Image
from swarmauri_watermark_hybrid import HybridWatermark


@pytest.mark.unit
def test_legacy_is_explicit_and_read_only():
    src = Image.new("RGB", (320, 320), "gray")
    modern = HybridWatermark()
    migration = HybridWatermark(legacy_crc16=True)
    payload = b"legacy"
    frame = payload + crc_hqx(payload, 0xFFFF).to_bytes(2, "big")
    # Recreate the original one-plane carrier independently of modern framing.
    with (
        patch.object(HybridWatermark, "_planes", 1),
        patch.object(HybridWatermark, "_pack", return_value=frame),
    ):
        old = modern.embed(src, payload)
    assert modern.extract(old) is None
    assert migration.extract(old) == payload
    assert (
        migration.extract(old.transpose(Image.Transpose.ROTATE_90)) == payload
    )
    assert not modern.detect(old.transpose(Image.Transpose.ROTATE_90))
    current = migration.embed(src, payload)
    assert current.tobytes() == modern.embed(src, payload).tobytes()
    assert modern.extract(current) == migration.extract(current) == payload
    assert HybridWatermark.model_validate_json(
        migration.model_dump_json()
    ).legacy_crc16
    with pytest.raises(ValueError):
        HybridWatermark(legacy_crc16="true")


@pytest.mark.unit
def test_invalid_input():
    provider = HybridWatermark()
    with pytest.raises(ValueError):
        provider.embed(Image.new("RGB", (512, 512)), b"short")
    with pytest.raises(ValueError):
        provider.embed(Image.new("RGBA", (512, 512)), b"abc123")
    assert provider.model_dump()["resource"] == "Watermark"


@pytest.mark.unit
def test_roundtrip():
    provider = HybridWatermark()
    image = Image.new("RGB", (512, 512), "gray")
    before = image.tobytes()
    payload = bytes([0, 0, 1, 10, 128, 255])
    output = provider.embed(image, payload)
    assert before == image.tobytes() != output.tobytes()
    stripped = Image.frombytes("RGB", output.size, output.tobytes())
    assert provider.extract(stripped) == payload
    assert not provider.detect(image)
    assert provider.extract(output.crop((0, 0, 384, 512))) == payload
    assert (
        provider.extract(output.resize((256, 256), Image.Resampling.LANCZOS))
        == payload
    )


@pytest.mark.unit
def test_dimensions():
    codec = HybridWatermark()
    with pytest.raises(ValueError):
        codec.embed(Image.new("RGB", (127, 128)), b"abcdef")
    src = Image.new("RGB", (385, 333), "gray")
    assert codec.extract(codec.embed(src, b"abcdef")) == b"abcdef"


@pytest.mark.unit
def test_pixel_phase():
    codec = HybridWatermark()
    marked = codec.embed(Image.new("RGB", (512, 512), "gray"), b"abcdef")
    assert codec.extract(marked.crop((27, 13, 411, 477))) == b"abcdef"
