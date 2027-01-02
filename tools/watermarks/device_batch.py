"""CUDA negative screening for the two default detectors, with CPU replay.

The host receives only border measurements, synchronization energies and
coherence bounds. Any plausible detection is decoded by the original SDK.
Importing this module does not load CUDA.
"""

from pathlib import Path
import numpy as np
from PIL import Image

from paired import _Matrices, device_deblur, gpu
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark
from swarmauri_base.watermarks._dwt_dct import _SIGN, _BANDS
from swarmauri_base.watermarks._registration import _basis, perspectives
from swarmauri_watermark_neural._weights import DECODER


def blocks(n):
    return ((n + 255) // 256,)


def angles(size, border):
    """Apply the SDK roll estimator to compact GPU border samples."""
    guesses = []
    for k, depth in enumerate(border[:16]):
        if not depth:
            continue
        w, h = size if k // 4 % 2 == 0 else size[::-1]
        x = w / 2 - w // (4 if k & 2 else 8) - 0.5
        y = h / 2 - depth
        radius = np.hypot(x, y)
        if radius >= h / 2:
            theta = np.arctan2(x, y) - np.arccos(h / 2 / radius)
            guesses.append((-1 if k & 1 else 1) * np.degrees(theta))
    result = []
    if len(guesses) >= 3:
        c = float(np.median(guesses))
        if 0.4 <= abs(c) <= 16:
            result.extend(
                (
                    round(c),
                    round(c, 1),
                    round(c - 0.3, 1),
                    round(c + 0.3, 1),
                    round(c) - 1,
                    round(c) + 1,
                )
            )
    if np.sum(border[16:] < 15) >= 3:
        result.extend((5, -5, 3, -3, 7, -7, 10, -10))
    return list(dict.fromkeys(v for v in result if v))


class DeviceBatch:
    """One CUDA context and a bounded batch of variable-size images."""

    def __init__(self, codecs):
        if (
            len(codecs) != 2
            or tuple(type(c) for c in codecs)
            != (HybridWatermark, NeuralWatermark)
            or any(
                c._step != 36
                or c.payload_bytes != 6
                or c.parity_bytes != 4
                or c.legacy_crc16
                or not c.geometry
                for c in codecs
            )
        ):
            raise ValueError("Only default six-byte readers are supported")
        self.codecs = codecs
        cp, self.warp, _, _ = gpu()
        self.cp = cp
        module = cp.RawModule(
            code=Path(__file__).with_name("screen.cu").read_text(),
            options=("--fmad=false",),
        )
        self.fn = {
            s: module.get_function(s)
            for s in (
                "enlarge gray weights scale edges align_grid "
                "project_tiles vote reduce_votes"
            ).split()
        }
        self.basis = cp.asarray(_basis(_BANDS[:2]))
        self.sign = cp.asarray(_SIGN, dtype=cp.int32)
        params = np.concatenate([np.asarray(v).ravel() for v in DECODER])
        if params.size != 321:
            raise ValueError("Decoder layout changed")
        self.params = cp.asarray(params)
        a = np.pi * (np.arange(8) + 0.5) / 8
        self.filters = cp.asarray(
            np.concatenate(
                [np.cos(f * a).repeat(2) / np.sqrt(8) for f in (1, 2)]
            )
        )
        self.replays = 0

    def launch(self, name, n, *args):
        self.fn[name](
            blocks(n),
            (256,),
            tuple(np.int32(x) if isinstance(x, int) else x for x in args),
        )

    def gray(self, rgb):
        out = self.cp.empty(rgb.shape[:2], dtype=np.uint8)
        self.launch("gray", out.size, rgb, out, out.size)
        return out

    def resize(self, src, factor):
        h, w = src.shape[:2]
        channels = 1 if src.ndim == 2 else 3
        for vertical, n in enumerate((w, h)):
            m = round(n * factor)
            weights = self.cp.empty((m, 9), dtype=np.int32)
            self.launch("weights", m, weights, n, m)
            shape = list(src.shape)
            shape[1 - vertical] = m
            out = self.cp.empty(shape, dtype=np.uint8)
            self.launch(
                "scale",
                out.size,
                src,
                out,
                weights,
                shape[1],
                shape[0],
                channels,
                vertical,
                src.shape[1],
            )
            src = out
        return src

    def prepare(self, rgb):
        cp = self.cp
        pixels = np.asarray(rgb)
        if (
            pixels.ndim != 3
            or pixels.shape[2] != 3
            or pixels.dtype != np.uint8
            or min(pixels.shape[:2]) < 224
            or pixels.size > 3 * 2048**2
        ):
            raise ValueError("Expected an eligible native RGB image")
        raw = cp.asarray(np.ascontiguousarray(pixels))
        gray = self.gray(raw)
        views = [gray] + [self.resize(gray, f) for f in (1.25, 1.5, 10 / 9)]
        edges = cp.empty((4, 20), dtype=np.int32)
        for i, v in enumerate(views):
            self.fn["edges"](
                (1,),
                (16,),
                (v, edges[i], np.int32(v.shape[1]), np.int32(v.shape[0])),
            )
        h, w = gray.shape
        energy = cp.zeros(256, dtype=np.float64)
        tmp = cp.empty((h - 15, w), dtype=np.float32)
        for step in range(2):
            self.launch(
                "align_grid",
                tmp.size,
                gray,
                tmp,
                energy,
                self.filters,
                w,
                h,
                step,
            )
        return raw, views, edges, energy

    def phases(self, images, offset=None):
        if images.ndim == 2:
            images = images[None, :, :]
        count, h, w = images.shape
        left, top = (0, 0) if offset is None else offset
        nx, ny = 2 * ((w - left) // 32), 2 * ((h - top) // 32)
        if offset is None:
            left, top = w // 2 - 8 * nx, h // 2 - 8 * ny
        phase = self.cp.empty((count, 2, ny, nx), dtype=np.float32)
        self.fn["project_tiles"](
            (nx * ny, count),
            (256,),
            (
                images,
                phase,
                self.basis,
                *map(np.int32, (w, h, nx, ny, left, top)),
            ),
        )
        return phase

    def ratios(self, phase, recovery=False, shifted=False, debug=None):
        cp = self.cp
        count, _, ny, nx = phase.shape
        cells = cp.zeros((count, 2048), dtype=np.float64)
        mass = cp.zeros((count, 2), dtype=np.float64)
        cfg = tuple(map(np.int32, (nx, ny, recovery)))
        self.fn["vote"](
            ((2 * nx * ny + 255) // 256, count),
            (256,),
            (
                phase,
                self.params,
                cells,
                mass,
                *cfg,
                debug if debug is not None else np.uint64(0),
            ),
        )
        shape = (count, 4 if recovery else 2, 256 if shifted else 1)
        out = cp.empty(shape, dtype=np.float64)
        self.fn["reduce_votes"](
            (shape[2], count, shape[1]),
            (128,),
            (cells, mass, self.sign, out, *cfg, np.int32(shifted)),
        )
        return out.ravel()

    def warped(self, v, matrices):
        h, w = v.shape
        # Bounded device scratch space even for an expanded 4 MP input.
        chunk = max(1, 32000000 // v.size)
        for i in range(0, len(matrices), chunk):
            params = self.cp.asarray(
                np.asarray(matrices[i : i + chunk], dtype=np.float64)
            )
            out = self.cp.empty((len(params), h, w), dtype=np.uint8)
            self.warp(
                ((w * h + 255) // 256, len(params)),
                (256,),
                (v, out, params, np.int32(w), np.int32(h)),
            )
            yield out

    def screen(self, raw, views, edges, energy):
        cp = self.cp
        gray = views[0]
        h, w = gray.shape
        # Mean squared vote, with the same complete-patch counts as the SDK.
        y, x = np.ogrid[:16, :16]
        energy = energy.reshape(16, 16) / (((h - y) // 16) * ((w - x) // 16))
        best = np.partition(energy.ravel(), -2)[-2:]
        ambiguous = best[1] - best[0] < 1e-6
        row, col = divmod(int(energy.argmax()), 16)
        direct = [self.ratios(self.phases(gray, (col, row)), shifted=True)]
        enlarged = cp.empty((2 * h, 2 * w), dtype=np.uint8)
        self.launch("enlarge", enlarged.size, gray, enlarged, w, enlarged.size)
        restored = self.gray(self.resize(raw, 4 / 3))
        for v in (
            gray,
            enlarged,
            restored,
            gray[:, ::-1],
            gray[::-1],
            gray[::-1, ::-1],
            gray.T,
            gray.T[::-1],
            gray.T[:, ::-1],
            gray.T[::-1, ::-1],
        ):
            direct.append(self.ratios(self.phases(cp.ascontiguousarray(v))))
        recovery = []

        def add(v):
            recovery.append(self.ratios(self.phases(v), recovery=True))

        for i, v in enumerate(views):
            add(v)
            recorder = _Matrices(v.shape[::-1])
            transforms = [
                Image.Image.rotate(recorder, -angle, Image.Resampling.BICUBIC)
                for angle in angles(recorder.size, edges[i])
            ]
            if i == 0:
                transforms.extend(perspectives(recorder))
            for batch in self.warped(v, transforms):
                add(batch)
        for v, sigma in zip(views, (1.0, 1.2)):
            add(device_deblur(v, sigma))
        return cp.concatenate(direct), cp.concatenate(recovery), ambiguous

    def classify(self, images):
        if not images:
            return []
        cp = self.cp
        prepared = [self.prepare(im) for im in images]
        edges = cp.stack([p[2] for p in prepared]).get()
        energies = cp.stack([p[3] for p in prepared]).get()
        results = [
            self.screen(p[0], p[1], e, q)
            for p, e, q in zip(prepared, edges, energies)
        ]
        # Only potential negatives are discharged by the GPU. Replay close
        # calls, nonfinite values, and every positive through both CPU readers.
        ratios = cp.concatenate([v for r in results for v in r[:2]]).get()
        offset = 0
        decisions = []
        for direct, recovery, ambiguous in results:
            a = ratios[offset : offset + direct.size]
            offset += direct.size
            b = ratios[offset : offset + recovery.size]
            offset += recovery.size
            decisions.append(
                bool(
                    ambiguous or not (np.all(a < 0.348) and np.all(b < 0.398))
                )
            )
        return decisions

    def extract(self, images):
        flags = self.classify(images)
        self.replays += sum(flags)
        return [
            tuple(
                c.extract(
                    im if isinstance(im, Image.Image) else Image.fromarray(im)
                )
                for c in self.codecs
            )
            if flag
            else (None, None)
            for im, flag in zip(images, flags, strict=True)
        ]
