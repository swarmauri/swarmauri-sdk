"""Blind registration candidates for modest display and camera distortions."""

from __future__ import annotations
from typing import TYPE_CHECKING
from collections.abc import Iterator
from functools import lru_cache

import numpy as np

if TYPE_CHECKING:
    from PIL import Image


@lru_cache(maxsize=4)
def _basis(bands: tuple) -> np.ndarray:
    """Fuse Haar LL and the selected DCT rows for fast candidate screening."""
    angles = np.pi * (np.arange(8) + 0.5) / 8
    kernels = [np.cos(f * angles).repeat(2) / np.sqrt(8) for f in range(3)]
    return np.asarray(
        [np.outer(kernels[i], kernels[j]).ravel() for i, j in bands],
        np.float32,
    ).T.copy()


def project(image: Image.Image, bands: tuple):
    w, h = image.size
    nx, ny = w // 32, h // 32
    left, top = w // 2 - 16 * nx, h // 2 - 16 * ny
    pixels = np.asarray(image)[top : top + 32 * ny, left : left + 32 * nx]
    blocks = pixels.reshape(2 * ny, 16, 2 * nx, 16).transpose(0, 2, 1, 3)
    coeff = blocks.reshape(-1, 256) @ _basis(bands)
    return coeff.T.reshape(len(bands), 2 * ny, 2 * nx)


def _angles(image: Image.Image):
    """Estimate roll from dark fill wedges along the four image borders."""
    a = np.asarray(image)
    guesses = []
    for edge in (a, np.rot90(a), np.rot90(a, 2), np.rot90(a, 3)):
        h, w = edge.shape
        for d in (w // 8, w // 4):
            for sign, col in ((1, d), (-1, w - 1 - d)):
                line = edge[: h // 6, col]
                good = np.flatnonzero(line > 12)
                if good.size and good[0]:
                    depth = good[0]
                    # Intersect the image edge with the rotated boundary.
                    x = w / 2 - d - 0.5
                    y = h / 2 - depth
                    radius = np.hypot(x, y)
                    if radius >= h / 2:
                        theta = np.arctan2(x, y) - np.arccos(h / 2 / radius)
                        guesses.append(sign * np.degrees(theta))
    if len(guesses) < 3:
        return
    center = float(np.median(guesses))
    if 0.4 <= abs(center) <= 16:
        for angle in dict.fromkeys(
            (
                round(center),
                round(center, 1),
                round(center - 0.3, 1),
                round(center + 0.3, 1),
                round(center) - 1,
                round(center) + 1,
            )
        ):
            if angle:
                yield angle


def rotation_angles(image: Image.Image) -> Iterator[float]:
    angles = list(_angles(image))
    # A dark subject can obscure the fill boundary. Probe both directions
    # when at least three corners are consistent with a filled rotation.
    w, h = image.size
    if (
        sum(
            image.getpixel(pt) < 15
            for pt in ((0, 0), (0, h - 1), (w - 1, 0), (w - 1, h - 1))
        )
        >= 3
    ):
        angles.extend((5, -5, 3, -3, 7, -7, 10, -10))
    yield from dict.fromkeys(angles)


def rotations(image: Image.Image) -> Iterator[Image.Image]:
    from PIL import Image

    for angle in rotation_angles(image):
        yield image.rotate(-angle, Image.Resampling.BICUBIC)


def perspectives(image: Image.Image) -> Iterator[Image.Image]:
    """Invert a small horizontal or vertical projective denominator."""
    from PIL import Image

    for magnitude in (0.04, 0.02, 0.06, 0.03, 0.05):
        for a, b in (
            (-magnitude, 0),
            (magnitude, 0),
            (0, -magnitude),
            (0, magnitude),
        ):
            yield image.transform(
                image.size,
                Image.Transform.PERSPECTIVE,
                (1, 0, 0, 0, 1, 0, a / image.width, b / image.height),
                resample=Image.Resampling.BICUBIC,
            )
