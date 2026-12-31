"""Exercise blind registration without original pixels or attack labels."""

from io import BytesIO
import numpy as np
import pytest
from PIL import Image, ImageFilter
from swarmauri_watermark_neural import NeuralWatermark
from swarmauri_base.watermarks._dwt_dct import _blocks, _BANDS
from swarmauri_base.watermarks._registration import project

pytestmark = pytest.mark.unit
R = Image.Resampling


def scene(size):
    rng = np.random.default_rng(321)
    low = Image.fromarray(rng.integers(30, 225, (40, 40, 3), dtype=np.uint8))
    return low.resize(size, R.BICUBIC)


def jpeg(im):
    stream = BytesIO()
    im.save(stream, "JPEG", quality=85)
    return Image.open(stream).convert("RGB")


def test_projection():
    image = scene((347, 416)).convert("L")
    spectrum = _blocks(image)[1]
    expected = np.stack([spectrum[:, :, i, j] for i, j in _BANDS])
    np.testing.assert_allclose(project(image, _BANDS), expected, atol=0.0003)


def test_blind_transform_recovery():
    codec = NeuralWatermark()
    src = scene((320, 320))
    data = b"camera"
    marked = codec.embed(src, data)
    screenshot = marked.resize((256, 256), R.BILINEAR)
    rotated = marked.rotate(5, R.BICUBIC)
    warped = marked.transform(
        marked.size,
        Image.Transform.PERSPECTIVE,
        (1, 0, 0, 0, 1, 0, 0.04 / 320, 0),
        resample=R.BICUBIC,
    )
    for view in (
        screenshot,
        rotated,
        marked.rotate(-7, R.BICUBIC),
        warped,
        marked.filter(ImageFilter.GaussianBlur(1)),
        jpeg(warped),
        jpeg(rotated.resize((256, 256), R.BILINEAR)),
    ):
        assert codec.extract(view) == data
    assert NeuralWatermark(geometry=False).extract(screenshot) is None
    assert codec.extract(src) is None


def test_erasure_retry():
    codec = NeuralWatermark()
    data = b"erase!"
    encoded = np.unpackbits(np.frombuffer(codec._pack(data), dtype=np.uint8))
    scores = encoded.astype(float) * 2 - 1
    scores[[24, 40, 56, 72]] *= -0.01
    assert codec._unpack(scores) is None
    assert codec._unpack(scores, soft=True) == data
    assert codec._unpack(np.zeros_like(scores), soft=True) is None


def test_deblur():
    codec = NeuralWatermark()
    marked = codec.embed(scene((320, 320)), b"detail")
    blurred = marked.filter(ImageFilter.GaussianBlur(1))
    exported = jpeg(blurred.resize((256, 256), R.BILINEAR))
    assert codec._deblur(exported.convert("L")) == b"detail"
    assert codec.extract(exported) == b"detail"
    assert codec._deblur(scene((320, 320)).convert("L")) is None
