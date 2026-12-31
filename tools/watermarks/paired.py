"""Paired native benchmark for the default Hybrid and Neural profiles."""

from functools import cache
from pathlib import Path
import os
import numpy as np
from PIL import Image
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark
from swarmauri_base.watermarks._registration import (
    perspectives,
    rotations,
    rotation_angles,
)


class _Matrices:
    """Collect the SDK's perspective parameters without rendering pixels."""

    def __init__(self, size):
        self.size = size
        self.width, self.height = size

    def transform(self, size, method, data, resample, fillcolor=None):
        if (
            size != self.size
            or fillcolor is not None
            or resample != Image.Resampling.BICUBIC
        ):
            raise ValueError("Unsupported perspective mapping")
        if method == Image.Transform.AFFINE:
            return (*data, 0, 0)
        if method == Image.Transform.PERSPECTIVE:
            return data
        raise ValueError(method)


@cache
def gpu():
    if os.name == "nt" and os.environ.get("WM_NVRTC"):
        handle = os.add_dll_directory(os.environ["WM_NVRTC"])
    else:
        handle = None
    import cupy as cp

    kernel = cp.RawKernel(
        Path(__file__).with_name("perspective.cu").read_text(),
        "warp",
        options=("--fmad=false",),
    )
    blur = cp.RawKernel(
        Path(__file__).with_name("deblur.cu").read_text(),
        "blur",
        options=("--fmad=false",),
    )
    return cp, kernel, blur, handle


def cuda_deblur(gray, sigma):
    cp, _, _, _ = gpu()
    for pixels in device_deblur(cp.asarray(np.asarray(gray)), sigma).get():
        yield Image.fromarray(pixels)


def device_deblur(src, sigma):
    cp, _, blur, _ = gpu()
    h, w = src.shape
    estimate = src.astype(cp.float32)
    scratch = cp.empty_like(estimate)
    out = cp.empty((2, h, w), dtype=cp.uint8)
    radius = int(4 * sigma + 0.5)
    kernel = np.exp(
        (-0.5 / (sigma * sigma)) * np.arange(-radius, radius + 1) ** 2
    )
    weights = cp.asarray((kernel / kernel.sum())[radius:])
    for step in range(6):
        blur(
            ((w * h + 255) // 256,),
            (256,),
            (
                estimate,
                scratch,
                src,
                out,
                weights,
                np.int32(w),
                np.int32(h),
                np.int32(radius),
                np.int32(step),
            ),
        )
    return out


def cuda_views(gray, rotate=False):
    recorder = _Matrices(gray.size)
    matrices = (
        [
            Image.Image.rotate(recorder, -angle, Image.Resampling.BICUBIC)
            for angle in rotation_angles(gray)
        ]
        if rotate
        else list(perspectives(recorder))
    )
    if not matrices:
        return
    cp, kernel, _, _ = gpu()
    w, h = gray.size
    params = np.asarray(matrices, dtype=np.float64)
    src = cp.asarray(np.asarray(gray))
    # Bound scratch space for large originals.
    chunk = max(1, 16_000_000 // (w * h))
    for i in range(0, len(params), chunk):
        batch = params[i : i + chunk]
        out = cp.empty((len(batch), h, w), dtype=cp.uint8)
        kernel(
            ((w * h + 255) // 256, len(batch)),
            (256,),
            (src, out, cp.asarray(batch), np.int32(w), np.int32(h)),
        )
        for pixels in out.get():
            yield Image.fromarray(pixels)


def paired(rgb, codecs, cuda=False):
    """Follow extract order while sharing identical recovery steps."""
    a, b = codecs
    if (
        type(a) is not HybridWatermark
        or type(b) is not NeuralWatermark
        or min(rgb.size) < 224
        or rgb.width * rgb.height > 2048**2
        or rgb.mode != "RGB"
        or not a.geometry
        or not b.geometry
        or (a.strength, a.parity_bytes, a.payload_bytes)
        != (b.strength, b.parity_bytes, b.payload_bytes)
        or type(a)._recover is not type(b)._recover
        or type(a)._deblur is not type(b)._deblur
    ):
        return tuple(c.extract(rgb) for c in codecs)
    hits = [None, None]

    def read(view, shifted=False):
        inputs = a._prepare(view, shifted)
        for i, c in enumerate(codecs):
            if hits[i] is None:
                hits[i] = c._read_prepared(*inputs, shifted)
        return None not in hits

    def recover(view):
        result = a._recover(view)
        if result is None:
            return False
        for i in range(2):
            if hits[i] is None:
                hits[i] = result
        return True

    if read(rgb):
        return tuple(hits)
    gray = rgb.convert("L")

    def scaled(factor):
        return gray.resize(
            tuple(round(s * factor) for s in gray.size),
            Image.Resampling.LANCZOS,
        )

    def registered(view):
        return recover(view) or any(
            map(recover, cuda_views(view, True) if cuda else rotations(view))
        )

    if registered(gray) or read(gray, True):
        return tuple(hits)
    enlarged = scaled(1.25)
    if registered(enlarged):
        return tuple(hits)
    if any(map(recover, (cuda_views if cuda else perspectives)(gray))):
        return tuple(hits)
    for factor, method in (
        (2, Image.Resampling.NEAREST),
        (4 / 3, Image.Resampling.LANCZOS),
    ):
        if read(
            rgb.resize(tuple(round(s * factor) for s in rgb.size), method)
        ):
            return tuple(hits)
    for t in Image.Transpose:
        if read(gray.transpose(t)):
            return tuple(hits)
    for factor in (1.5, 10 / 9):
        if registered(scaled(factor)):
            return tuple(hits)
    if cuda:
        for view, sigma in ((gray, 1.0), (enlarged, 1.2)):
            if any(map(recover, cuda_deblur(view, sigma))):
                break
        return tuple(hits)
    result = a._deblur(gray)
    return tuple(result if hit is None else hit for hit in hits)
