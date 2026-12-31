"""Blind, center-anchored Haar/DCT quantization watermark."""

from __future__ import annotations
from typing import TYPE_CHECKING
from abc import abstractmethod
from typing import Literal
from zlib import crc32
from pydantic import Field

import numpy as np
from swarmauri_base.ComponentBase import ComponentBase
from .WatermarkBase import WatermarkBase

from ._registration import project, rotations, perspectives

if TYPE_CHECKING:
    from PIL import Image
    from PIL.Image import Image as _ImageType
else:
    from typing import Any as _ImageType

# Fixed spatial interleaving and polarity are part of the wire format.
_ORDER = np.random.default_rng(703).permutation(64).reshape(8, 8)
_SIGN = np.random.default_rng(704).choice([-1, 1], size=(16, 16))
_BANDS = ((1, 2), (2, 1), (1, 1), (2, 2))


def _synchronize(votes: np.ndarray) -> tuple[int, int]:
    """Align the repeating polarity pattern after whole-block translations."""
    rows, cols = np.ogrid[: votes.shape[0], : votes.shape[1]]
    cells = np.bincount(
        ((rows % 16) * 16 + cols % 16).ravel(),
        weights=votes.ravel(),
        minlength=256,
    ).reshape(16, 16)
    # Consider each of the 16 x 16 phases once. Pick by agreement across
    # repeats, before checking the CRC on the single strongest candidate.
    periodic = np.tile(cells, (2, 2))
    shifts = np.lib.stride_tricks.sliding_window_view(periodic, (16, 16))[
        :16, :16
    ]
    aligned = (shifts * _SIGN).reshape(256, 2, 8, 2, 8).sum(axis=(1, 3))
    return divmod(int(np.abs(aligned).sum(axis=(1, 2)).argmax()), 16)


def _pixel_phase(image: Image.Image, step: float) -> tuple[int, int]:
    """Estimate the block origin by strength at quantizer centers."""
    from scipy.ndimage import correlate1d

    # Project each sliding 16x16 patch onto the separable Haar LL / DCT
    # basis for coefficient (1, 2). Use only complete patches.
    y = np.asarray(image.convert("L"), dtype=np.float32)
    angles = np.pi * (np.arange(8) + 0.5) / 8
    for axis in (0, 1):
        kernel = np.cos((axis + 1) * angles).repeat(2) / np.sqrt(8)
        y = correlate1d(y, kernel, axis=axis)
    votes = np.sin(np.pi * y[8:-7, 8:-7] / step)
    rows, cols = np.ogrid[: votes.shape[0], : votes.shape[1]]
    phase = ((rows % 16) * 16 + cols % 16).ravel()
    energy = np.bincount(phase, weights=votes.ravel() ** 2) / np.bincount(
        phase
    )
    row, col = divmod(int(energy.argmax()), 16)
    return row, col


def _blocks(image: Image.Image):
    """Center complete blocks for symmetric crops."""
    from scipy.fft import dctn

    w, h = image.size
    nx, ny = w // 32, h // 32
    if min(nx, ny) < 4:
        raise ValueError("At least 128 pixels per side required")
    left, top = w // 2 - 16 * nx, h // 2 - 16 * ny
    box = (left, top, left + 32 * nx, top + 32 * ny)
    y = np.asarray(image.crop(box).convert("L"), dtype=np.float32)
    # Orthonormal 2D Haar LL. Detail bands are unchanged during synthesis.
    # Sums of four 8-bit samples are exact in float32.
    ll = y[::2, ::2] + y[::2, 1::2]
    ll += y[1::2, ::2]
    ll += y[1::2, 1::2]
    ll *= 0.5
    ll = ll.reshape(ny * 2, 8, nx * 2, 8)
    spectrum = dctn(ll.transpose(0, 2, 1, 3), axes=(-2, -1), norm="ortho")
    rows, cols = np.ogrid[-ny:ny, -nx:nx]
    return (
        box,
        spectrum,
        _ORDER[rows % 8, cols % 8],
        _SIGN[rows % 16, cols % 16],
    )


@ComponentBase.register_model()
class DwtDctWatermarkBase(WatermarkBase[_ImageType]):
    """Shared Haar/DCT transform, frame correction and blind registration."""

    type: Literal["DwtDctWatermarkBase"] = "DwtDctWatermarkBase"
    payload_bytes: int = Field(
        default=6, ge=1, le=16, strict=True, frozen=True
    )
    parity_bytes: Literal[4, 8] = Field(default=4, frozen=True)
    strength: float = Field(default=1.0, ge=0.5, le=1.5, frozen=True)
    adaptive: bool = True
    geometry: bool = True

    @property
    def _step(self) -> float:
        return 36.0 * self.strength

    @property
    def _planes(self) -> int:
        return (self.payload_bytes + 4 + self.parity_bytes + 7) // 8

    def _pack(self, payload: bytes) -> bytes:
        from reedsolo import RSCodec

        body = payload + crc32(payload).to_bytes(4, "big")
        coded = bytes(RSCodec(self.parity_bytes).encode(body))
        # Repeat the start of the codeword in unused coefficient slots.
        return coded + coded[: 8 * self._planes - len(coded)]

    def _unpack(
        self, scores: np.ndarray, *, soft: bool = False
    ) -> bytes | None:
        from reedsolo import RSCodec, ReedSolomonError

        size = self.payload_bytes + 4 + self.parity_bytes
        bits = scores.ravel().copy()
        extra = bits.size - size * 8
        bits[:extra] += bits[size * 8 :]
        frame = np.packbits(bits[: size * 8] > 0).tobytes()
        decoder = RSCodec(self.parity_bytes)
        erasures = [None]
        if soft:
            uncertain = (
                np.abs(bits[: size * 8]).reshape(-1, 8).min(axis=1).argsort()
            )
            erasures.extend(uncertain[:n].tolist() for n in (2, 4))
        for positions in erasures:
            try:
                body = bytes(decoder.decode(frame, erase_pos=positions)[0])
            except ReedSolomonError:
                continue
            if crc32(body[:-4]) == int.from_bytes(body[-4:], "big"):
                return body[:-4]
        return None

    @abstractmethod
    def _delta(self, phase, target):
        """Return the coefficient adjustment for each encoded bit."""

    @abstractmethod
    def _votes(self, phase):
        """Return soft bit decisions for the carrier phases."""

    def _legacy_payload(self, scores, index, shifted):
        return None

    def embed(self, image: Image.Image, payload: bytes) -> Image.Image:
        from PIL import Image
        from scipy.fft import idctn

        self.validate_payload(payload, self.payload_bytes)
        if image.mode != "RGB":
            raise ValueError("Supply an RGB image")
        bits = np.unpackbits(
            np.frombuffer(self._pack(payload), dtype=np.uint8)
        ).reshape(-1, 64)
        box, spectrum, index, sign = _blocks(image)
        delta = np.zeros_like(spectrum)
        # Reduce changes in low-texture blocks.
        texture = np.sqrt(np.mean(spectrum[:, :, 3:, 3:] ** 2, axis=(2, 3)))
        gain = 0.78 + 0.22 * np.minimum(texture / 8, 1) if self.adaptive else 1
        for plane, (i, j) in enumerate(_BANDS[: self._planes]):
            phase = spectrum[:, :, i, j] / self._step
            target = (bits[plane, index].astype(float) * 2 - 1) * sign
            delta[:, :, i, j] = self._step * gain * self._delta(phase, target)
        correction = idctn(delta, axes=(-2, -1), norm="ortho").transpose(
            0, 2, 1, 3
        )
        correction = (
            correction.reshape(index.shape[0] * 8, -1)
            .repeat(2, 0)
            .repeat(2, 1)
            / 2
        )
        rgb = np.asarray(image.crop(box), dtype=np.float32)
        updated = np.clip(
            np.rint(rgb + correction[:, :, None]), 0, 255
        ).astype(np.uint8)
        result = image.copy()
        result.paste(Image.fromarray(updated), box)
        return result

    def _read(self, image: Image.Image, shifted: bool = False) -> bytes | None:
        return self._read_prepared(*self._prepare(image, shifted), shifted)

    def _prepare(self, image: Image.Image, shifted: bool):
        if shifted:
            row, col = _pixel_phase(image, self._step)
            # Trim symmetrically within the estimated grid.
            w = (image.width - col) // 32 * 32
            h = (image.height - row) // 32 * 32
            image = image.crop((col, row, col + w, row + h))
        _, spectrum, index, sign = _blocks(image)
        phase = (
            np.stack([spectrum[:, :, i, j] for i, j in _BANDS[: self._planes]])
            / self._step
        )
        return phase, index, sign

    def _read_prepared(
        self, phase, index, sign, shifted: bool
    ) -> bytes | None:
        votes = self._votes(phase)
        if shifted:
            y, x = _synchronize(votes[0])
            rows, cols = np.ogrid[: index.shape[0], : index.shape[1]]
            index = _ORDER[(rows - y) % 8, (cols - x) % 8]
            sign = _SIGN[(rows - y) % 16, (cols - x) % 16]
        scores = np.array(
            [
                np.bincount(index.ravel(), weights=(v * sign).ravel())
                for v in votes
            ]
        )
        if np.abs(scores).sum() / votes.size >= 0.35:
            decoded = self._unpack(scores)
            if decoded is not None:
                return decoded
        return self._legacy_payload(scores, index, shifted)

    def _recover(self, image: Image.Image) -> bytes | None:
        """Use gain compensation and erasures only on coherent block grids."""
        phase = project(image, _BANDS[: self._planes]) / self._step
        _, h, w = phase.shape
        r, c = np.ogrid[-h // 2 : h // 2, -w // 2 : w // 2]
        sign = _SIGN[r % 16, c % 16]
        index = _ORDER[r % 8, c % 8].ravel()
        # Longer coefficient excursions amplify small interpolation errors.
        # Weight these votes less after resampling.
        reliability = 1 / (1 + (phase / 2.5) ** 2)
        for gain, weights in (
            (1.0, np.ones_like(phase)),
            (1.0, reliability),
            (1.16, reliability),
            (1.32, reliability),
        ):
            votes = np.sin(np.pi * gain * phase) * weights
            scores = np.array(
                [np.bincount(index, weights=(v * sign).ravel()) for v in votes]
            )
            if np.abs(scores).sum() < 0.4 * weights.sum():
                continue
            recovered = self._unpack(scores, soft=True)
            if recovered is not None:
                return recovered
        return None

    def extract(self, image: Image.Image) -> bytes | None:
        from PIL import Image

        side = min(image.size)
        if side >= 128:
            result = self._read(image)
            if result is not None or not self.geometry:
                return result
        if not self.geometry or side < 64:
            return None
        gray = image.convert("L")
        # Limit the extra search budget. Keep the native and legacy paths
        # available on very large images and small thumbnails.
        extended = side >= 144 and image.width * image.height <= 2048**2
        if extended:
            result = self._recover(gray)
            if result is not None:
                return result
            for candidate in rotations(gray):
                result = self._recover(candidate)
                if result is not None:
                    return result
        if side >= 224:
            result = self._read(gray, shifted=True)
            if result is not None:
                return result
        if extended and side >= 224:
            size = tuple(round(s * 1.25) for s in gray.size)
            scaled = gray.resize(size, Image.Resampling.LANCZOS)
            result = self._recover(scaled)
            if result is not None:
                return result
            for candidate in rotations(scaled):
                result = self._recover(candidate)
                if result is not None:
                    return result
        if extended and side >= 224:
            for candidate in perspectives(gray):
                result = self._recover(candidate)
                if result is not None:
                    return result
        for factor, method in (
            (2, Image.Resampling.NEAREST),
            (4 / 3, Image.Resampling.LANCZOS),
        ):
            size = tuple(round(s * factor) for s in image.size)
            if min(size) < 128:
                continue
            restored = image.resize(size, method)
            result = self._read(restored)
            if result is not None:
                return result
            if extended and side < 224:
                scaled = restored.convert("L")
                for view in (
                    scaled,
                    scaled.transpose(Image.Transpose.ROTATE_270),
                    scaled.transpose(Image.Transpose.ROTATE_90),
                ):
                    result = self._recover(view)
                    if result is not None:
                        return result
                if min(size) >= 224 and image.width != image.height:
                    result = self._read(scaled, shifted=True)
                    if result is not None:
                        return result
        if side >= 128:
            for transform in Image.Transpose:
                result = self._read(gray.transpose(transform))
                if result is not None:
                    return result
        if extended:
            for factor in (
                (1.5, 10 / 9) if side >= 224 else (1.25, 1.5, 10 / 9)
            ):
                size = tuple(round(s * factor) for s in gray.size)
                scaled = gray.resize(size, Image.Resampling.LANCZOS)
                result = self._recover(scaled)
                if result is not None:
                    return result
                for candidate in rotations(scaled):
                    result = self._recover(candidate)
                    if result is not None:
                        return result
        return self._deblur(gray) if extended else None

    def _deblur(self, gray: Image.Image) -> bytes | None:
        """Bounded Gaussian deconvolution after registration has failed."""
        from PIL import Image

        from scipy.ndimage import gaussian_filter

        for scale, sigma in ((1.0, 1.0), (1.25, 1.2)):
            view = gray
            if scale != 1:
                size = tuple(round(s * scale) for s in gray.size)
                view = gray.resize(size, Image.Resampling.LANCZOS)
            # Van Cittert iteration. Early stopping limits noise amplification.
            observed = np.asarray(view, dtype=np.float32)
            estimate = observed.copy()
            for iteration in range(3):
                estimate += observed - gaussian_filter(estimate, sigma)
                if iteration == 1:
                    continue
                pixels = np.clip(np.rint(estimate), 0, 255).astype(np.uint8)
                result = self._recover(Image.fromarray(pixels))
                if result is not None:
                    return result
        return None
