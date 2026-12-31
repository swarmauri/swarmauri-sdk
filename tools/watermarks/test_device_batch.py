"""CPU-only smoke checks and opt-in device differential tests."""

import os
from io import BytesIO
from unittest.mock import patch
import numpy as np
from PIL import Image, ImageFilter
import pytest

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    import batch_pilot
from device_batch import DeviceBatch, angles
from swarmauri_base.watermarks._dwt_dct import _pixel_phase, _BANDS
from swarmauri_base.watermarks._registration import (
    project,
    rotation_angles,
    perspectives,
)

CUDA = pytest.mark.skipif(
    not os.environ.get("WM_TEST_CUDA"), reason="CUDA pilot only"
)
CODECS = batch_pilot.native.independent.CODECS


def sample():
    return Image.fromarray(
        np.random.default_rng(420).integers(
            10, 245, (351, 423, 3), dtype=np.uint8
        )
    )


def test_cpu_batch():
    raw = BytesIO()
    sample().save(raw, "PNG")
    data = raw.getvalue()
    rows = list(
        batch_pilot.evaluate(
            [("one", data, None), ("two", None, "invalid")], 1, 3, None
        )
    )
    assert rows[0][3] == batch_pilot.native.observe(data, 2048**2)[1]
    assert rows[1] == ("two", "invalid", 0, None)


@CUDA
def test_intermediates():
    device = DeviceBatch(CODECS)
    for im in (sample(), sample().rotate(5), sample().resize((640, 480))):
        raw, views, edges, en = device.prepare(im)
        for view, edge in zip(views, edges.get()):
            g = im.convert("L").resize(
                view.shape[::-1], Image.Resampling.LANCZOS
            )
            assert np.array_equal(view.get(), np.asarray(g))
            assert angles(g.size, edge) == list(rotation_angles(g))
        restored = device.resize(raw, 4 / 3)
        scaled = im.resize(restored.shape[:2][::-1], Image.Resampling.LANCZOS)
        assert np.array_equal(restored.get(), np.asarray(scaled))
        y, x = np.ogrid[:16, :16]
        energy = en.get().reshape(16, 16) / (
            ((im.height - y) // 16) * ((im.width - x) // 16)
        )
        assert _pixel_phase(im, 36) == divmod(int(energy.argmax()), 16)
        p = device.phases(views[0])
        phase = p.get()[0]
        expected, index, sign = CODECS[0]._prepare(im, False)
        projection = project(im.convert("L"), _BANDS[:2]) / 36
        np.testing.assert_allclose(phase, expected, atol=2e-5, rtol=0)
        np.testing.assert_allclose(phase, projection, atol=2e-5, rtol=0)
        debug = device.cp.empty((2, *phase.shape), dtype=np.float64)
        ratios = device.ratios(p, debug=debug).get()
        for codec, actual, bound in zip(CODECS, debug.get(), ratios):
            votes = codec._votes(expected)
            np.testing.assert_allclose(actual, votes, atol=1e-4, rtol=0)
            norm = sum(
                abs(
                    np.bincount(index.ravel(), weights=(v * sign).ravel())
                ).sum()
                for v in votes
            )
            assert norm / votes.size <= bound + 0.0001
        ratios = device.ratios(p, recovery=True).get()
        rel = 1 / (1 + (projection / 2.5) ** 2)
        for ratio, (gain, wt) in zip(
            ratios,
            ((1, np.ones_like(rel)), (1, rel), (1.16, rel), (1.32, rel)),
        ):
            votes = np.sin(np.pi * gain * projection) * wt
            norm = sum(
                abs(
                    np.bincount(index.ravel(), weights=(v * sign).ravel())
                ).sum()
                for v in votes
            )
            assert abs(norm / wt.sum() - ratio) < 0.0001


@CUDA
def test_decisions():
    device = DeviceBatch(CODECS)
    for codec in CODECS:
        im = sample()
        marked = codec.embed(im, b"paired")
        assert codec.extract(marked) == b"paired"
        images = [
            im,
            marked,
            marked.rotate(5, Image.Resampling.BICUBIC),
            next(perspectives(marked)),
            marked.transpose(Image.Transpose.ROTATE_90),
            marked.filter(ImageFilter.GaussianBlur(1.0)),
            marked.crop((10, 14, 410, 340)),
            marked.resize((338, 281), Image.Resampling.LANCZOS),
        ]
        expected = [tuple(c.extract(i) for c in CODECS) for i in images]
        assert device.extract(images) == expected
        assert 0 < device.replays < 2 * len(images)
        assert device.extract([np.asarray(marked)]) == [expected[1]]


@CUDA
def test_wrapping_and_tied_alignment():
    device = DeviceBatch(CODECS)
    # Every phase in this fixture is on a neural wrap boundary.
    phase = device.cp.ones((1, 2, 16, 16), dtype=np.float32)
    assert device.ratios(phase).get()[1] >= 2
    assert device.classify([Image.new("RGB", (224, 224))]) == [True]
