"""Run the development comparison with the optional TrustMark reference."""

import hashlib
import json
import platform
from importlib.metadata import version
from io import BytesIO
from pathlib import Path
from scoring import mean, successes, recovery
from swarmauri_measurement_falsepositiverate import (
    FalsePositiveRateMeasurement,
)
from swarmauri_evaluator_watermark_fidelity import WatermarkFidelityEvaluator
from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)
from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator

import numpy as np
import skimage.data
from PIL import Image, ImageOps, PngImagePlugin
from scoring import quality
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark


TARGETS = {
    "original": 1,
    "metadata": 1,
    "png": 1,
    "jpeg85": 0.99,
    "jpeg70": 0.95,
    "half": 0.95,
    "three_quarters": 0.95,
    "rotate90": 0.95,
    "mirror": 0.95,
    "crop75": 0.9,
    "offset75": 0.9,
    "unaligned75": 0.9,
    "vertical75": 0.9,
    "psnr": 40,
    "ssim": 0.98,
    "false_positive": 1e-6,
}


def samples():
    """Use only bundled examples plus deterministic synthetic controls."""
    folder = Path(skimage.data.__file__).parent
    for name in (
        "astronaut brick camera cell chelsea chessboard_RGB clock_motion "
        "coffee coins grass gravel horse hubble_deep_field ihc "
        "logo moon motorcycle_left page retina rocket"
    ).split():
        file = folder / (
            name
            + (
                ".jpg"
                if name in ("hubble_deep_field", "retina", "rocket")
                else ".png"
            )
        )
        with Image.open(file) as src:
            yield (
                name,
                ImageOps.fit(
                    src.convert("RGB"),
                    (512, 512),
                    method=Image.Resampling.LANCZOS,
                ),
            )
    for color in ("black", "white", "gray"):
        yield color, Image.new("RGB", (512, 512), color)
    yield (
        "gradient",
        Image.fromarray(
            np.tile(np.arange(256, dtype=np.uint8).repeat(2), (512, 1))
        ).convert("RGB"),
    )


def holdout():
    root = Path(__file__).resolve().parents[2]
    fixtures = root / "pkgs/30-standard-kernel/swarmauri_standard/tests/static"
    seen = set()
    for path in sorted((root / "assets").glob("swarmauri*.png")) + sorted(
        fixtures.glob("*.png")
    ):
        with Image.open(path) as src:
            image = ImageOps.fit(
                src.convert("RGB"), (512, 512), method=Image.Resampling.LANCZOS
            )
        digest = hashlib.sha256(image.tobytes()).digest()
        if digest not in seen:
            seen.add(digest)
            yield path.name, image


def encode(image, fmt, **kwargs):
    stream = BytesIO()
    image.save(stream, fmt, **kwargs)
    return stream.getvalue()


def decode(blob):
    with Image.open(BytesIO(blob)) as src:
        return src.convert("RGB")


def variants(image):
    yield "original", image
    info = PngImagePlugin.PngInfo()
    info.add_text("benchmark", "strip this text chunk")
    blob = encode(image, "PNG", pnginfo=info)
    # Drop only tEXt chunks, preserving the exact IDAT stream.
    clean = bytearray(blob[:8])
    pos = 8
    while pos < len(blob):
        end = pos + 12 + int.from_bytes(blob[pos : pos + 4], "big")
        if blob[pos + 4 : pos + 8] != b"tEXt":
            clean.extend(blob[pos:end])
        pos = end
    stripped = decode(clean)
    assert len(clean) < len(blob) and stripped.tobytes() == image.tobytes()
    yield "metadata", stripped
    yield "png", decode(encode(image, "PNG", compress_level=9))
    for q in (85, 70):
        yield f"jpeg{q}", decode(encode(image, "JPEG", quality=q))
    yield "three_quarters", image.resize((384, 384), Image.Resampling.LANCZOS)
    yield "rotate90", image.transpose(Image.Transpose.ROTATE_90)
    yield "mirror", image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    yield "half", image.resize((256, 256), Image.Resampling.LANCZOS)
    yield "crop75", image.crop((64, 0, 448, 512))
    yield "offset75", image.crop((0, 0, 384, 512))
    yield "unaligned75", image.crop((27, 0, 411, 512))
    yield "vertical75", image.crop((0, 21, 512, 405))


def run(codec, inputs):
    rows = []
    for name, src in inputs:
        payload = hashlib.sha256(name.encode()).digest()[:6]
        marked = codec.embed(src, payload)
        row = {"image": name, "payload": payload.hex()}
        row.update(quality(src, marked))
        for key, variant in variants(marked):
            decoded = codec.extract(variant)
            row[key] = decoded.hex() if decoded is not None else None
        row["negative"] = codec.detect(src)
        rows.append(row)
    result = summarize(rows)
    print(codec.type, result["scores"], flush=True)
    return result


def summarize(rows):
    fidelity = WatermarkFidelityEvaluator(
        thresholds={k: TARGETS[k] for k in ("psnr", "ssim")}
    )
    robust = WatermarkRobustnessEvaluator(
        thresholds={
            k: v
            for k, v in TARGETS.items()
            if k not in (*fidelity.thresholds, "false_positive")
        }
    )
    scores = {
        key: recovery(((r, r[key]) for r in rows), "payload")["ratio"]
        for key in robust.thresholds
    }
    scores.update(
        {key: mean(r[key] for r in rows) for key in fidelity.thresholds}
    )
    scores["false_positive"] = FalsePositiveRateMeasurement.from_counts(
        successes(r["negative"] for r in rows), len(rows)
    )
    verdict = {
        k: v == "pass"
        for policy in (fidelity, robust)
        for k, v in policy.evaluate(scores).checks.items()
    }
    # Small samples cannot establish ppm performance.
    detection = WatermarkDetectionEvaluator(
        thresholds={"false_positive": TARGETS["false_positive"]}
    )
    verdict["false_positive"] = (
        False if detection.evaluate(scores).status == "fail" else None
    )
    return {"scores": scores, "meets_sample_target": verdict, "rows": rows}


if __name__ == "__main__":
    import torch
    from reference import TrustMarkReference

    torch.set_num_threads(4)
    results = {
        "python": platform.python_version(),
        "packages": {
            n: version(n)
            for n in (
                "torch",
                "torchvision",
                "trustmark",
                "swarmauri_watermark_hybrid",
                "swarmauri_watermark_neural",
                "numpy",
                "pillow",
                "scipy",
                "scikit-image",
            )
        },
        "targets": TARGETS,
    }
    for codec in (HybridWatermark(), NeuralWatermark(), TrustMarkReference()):
        results[codec.type] = {
            "development": run(codec, samples()),
            "holdout": run(codec, holdout()),
        }
    Path(__file__).with_name("results.json").write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf8"
    )
