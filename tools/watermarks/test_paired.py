"""Checks for the optional native benchmark accelerator."""

from io import BytesIO
import os
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
from PIL import Image
import pytest
from scipy.ndimage import gaussian_filter
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark
from swarmauri_base.watermarks._registration import perspectives, rotations
from paired import paired, cuda_views, cuda_deblur
from stream_coco import entries


def sample():
    pixels = np.random.default_rng(72).integers(
        20, 230, (259, 331, 3), dtype=np.uint8
    )
    return Image.fromarray(pixels)


@pytest.mark.parametrize("cuda", [False, True])
def test_payload_parity(cuda):
    if cuda and not os.getenv("WM_TEST_CUDA"):
        pytest.skip("CUDA pilot only")
    codecs = (HybridWatermark(), NeuralWatermark())
    img = sample()
    for codec in codecs:
        marked = codec.embed(img, b"paired")
        assert codec.extract(marked) == b"paired"
        for view in (
            img,
            marked,
            marked.rotate(5),
            marked.transpose(Image.Transpose.ROTATE_90),
        ):
            assert paired(view, codecs, cuda) == tuple(
                c.extract(view) for c in codecs
            )


@pytest.mark.skipif(not os.getenv("WM_TEST_CUDA"), reason="CUDA pilot only")
def test_pixel_parity():
    for gray in (
        sample().convert("L").rotate(5),
        Image.new("L", (640, 480), 125),
    ):
        for rotate, generate in ((False, perspectives), (True, rotations)):
            for candidate, expected in zip(
                cuda_views(gray, rotate), generate(gray), strict=True
            ):
                np.testing.assert_array_equal(
                    np.asarray(candidate), np.asarray(expected)
                )
        for sigma in (1.0, 1.2):
            obs = np.asarray(gray, dtype=np.float32)
            est = obs.copy()
            results = iter(cuda_deblur(gray, sigma))
            for i in range(3):
                est += obs - gaussian_filter(est, sigma)
                if i != 1:
                    np.testing.assert_array_equal(
                        np.asarray(next(results)),
                        np.clip(np.rint(est), 0, 255),
                    )


def test_streamed_members():
    data = BytesIO()
    with ZipFile(data, "w", ZIP_DEFLATED) as archive:
        archive.writestr("train/", "")
        archive.writestr("train/x.jpg", b"data")
    name, raw, offset = next(entries(bytes([x]) for x in data.getvalue()))
    assert (name, raw) == ("train/x.jpg", b"data")
    assert data.getvalue()[offset : offset + 4] == b"PK\x01\x02"
