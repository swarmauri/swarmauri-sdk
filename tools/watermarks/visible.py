"""Measure visible text on the same 5,000 COCO images as the blind trials."""

import gzip
import hashlib
import json
import os
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO
from pathlib import Path
from time import perf_counter_ns
from zipfile import ZipFile
from importlib.metadata import version

from scoring import mean, percentile
from swarmauri_measurement_watermarkcoverage import (
    WatermarkCoverageMeasurement,
)
from swarmauri_measurement_strongcoverage import StrongCoverageMeasurement
from swarmauri_measurement_meandelta import MeanDeltaMeasurement
from swarmauri_measurement_renderinglatency import RenderingLatencyMeasurement
from swarmauri_measurement_exportstrongcoverage import (
    ExportStrongCoverageMeasurement,
)
from swarmauri_measurement_watermarkretention import (
    WatermarkRetentionMeasurement,
)
from PIL import Image, ImageOps
from scoring import quality
from swarmauri_watermark_visible import VisibleWatermark

OUT = Path(__file__).parent / "evidence"
LABEL = "SWARMAURI"
CORNERS = ("bottom_right", "bottom_left", "top_right", "top_left")
MODES = {"background": VisibleWatermark(mode="background")}
for mode in ("corner", "both"):
    for corner in CORNERS:
        MODES[f"{mode}_{corner}"] = VisibleWatermark(mode=mode, corner=corner)


def export(im):
    data = BytesIO()
    im.resize((160, 160), Image.Resampling.LANCZOS).save(
        data, "JPEG", quality=85
    )
    return Image.open(data).convert("RGB")


def trial(batch):
    rows = []
    with ZipFile(Path(os.environ["WM_DATA"]) / "val2017.zip") as archive:
        for name, sha in batch:
            with Image.open(BytesIO(archive.read(name))) as im:
                src = ImageOps.fit(
                    im.convert("RGB"),
                    (320, 320),
                    method=Image.Resampling.LANCZOS,
                )
            if hashlib.sha256(src.tobytes()).hexdigest() != sha:
                raise ValueError(f"Mismatched pixels for {name}")
            base = export(src)
            row = {"file": name}
            for key, codec in MODES.items():
                start = perf_counter_ns()
                marked = codec.apply(src, LABEL)
                end = perf_counter_ns()
                pair = src, marked
                metrics = dict(
                    coverage=WatermarkCoverageMeasurement()(pair),
                    strong_coverage=StrongCoverageMeasurement()(pair),
                    mean_delta=MeanDeltaMeasurement()(pair),
                    render_ms=RenderingLatencyMeasurement()((start, end)),
                    **quality(src, marked),
                    half_jpeg85_strong=ExportStrongCoverageMeasurement()(
                        (base, export(marked))
                    ),
                    crop_retained=WatermarkRetentionMeasurement()(
                        (src, marked, (27, 0, 267, 320))
                    ),
                )
                row[key] = metrics
            rows.append(row)
    return rows


def summarize(rows):
    summary = {
        "label": LABEL,
        "images": len(rows),
        "versions": {
            p: version(p) for p in ("pillow", "numpy", "scikit-image")
        },
        "modes": {},
    }
    for key, codec in MODES.items():
        stats = {}
        for field in rows[0][key]:
            vals = [r[key][field] for r in rows]
            stats[field] = {
                "mean": mean(vals),
                "p50": percentile(vals, 50),
                "p95": percentile(vals, 95),
            }
        summary["modes"][key] = stats
    return summary


if __name__ == "__main__":
    source = json.loads(
        gzip.decompress((OUT / "coco-trials.json.gz").read_bytes())
    )
    inputs = [(r["file"], r["sha"]) for r in source]
    assert len(set(inputs)) == 5000
    rows = []
    with ProcessPoolExecutor(5) as pool:
        for group in pool.map(
            trial, [inputs[i : i + 25] for i in range(0, len(inputs), 25)]
        ):
            rows.extend(group)
            if len(rows) % 500 == 0:
                print(len(rows), flush=True)
    summary = summarize(rows)
    (OUT / "visible.json").write_text(
        json.dumps(summary, indent=2, allow_nan=False) + "\n"
    )
    raw = json.dumps(rows, separators=(",", ":"), allow_nan=False).encode()
    (OUT / "visible-trials.json.gz").write_bytes(gzip.compress(raw, mtime=0))
