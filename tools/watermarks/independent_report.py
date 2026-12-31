"""Check completeness, deduplicate inputs and audit detections."""

from unittest.mock import patch
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import gzip
from scoring import bounds, mean, percentile, at_target, recovery, successes


import numpy as np
from PIL import Image
from swarmauri_measurement_distinctimagecount import (
    DistinctImageCountMeasurement,
)
from independent import ROOT, CODECS

OUT = Path(__file__).resolve().parent / "evidence"
NAMES = [codec.type for codec in CODECS]


def replay(dataset, shard, hit):
    index, digest, name, value = hit
    if dataset == "draw":
        data = np.memmap(
            ROOT / f"{shard:03}.bin",
            mode="r",
            dtype=np.uint8,
            shape=(11300, 28, 28),
        )
        img = Image.fromarray(data[index]).resize(
            (128, 128), Image.Resampling.BILINEAR
        )
    else:
        data = np.memmap(
            ROOT / "cifar.bin", mode="r", dtype=np.uint8, shape=(60000, 3073)
        )
        img = Image.fromarray(
            data[index, 1:].reshape(3, 32, 32).transpose(1, 2, 0)
        ).resize((128, 128), Image.Resampling.LANCZOS)
    codec = CODECS[NAMES.index(name)]
    if hashlib.sha256(img.tobytes()).hexdigest() != digest or codec.extract(
        img
    ) != bytes.fromhex(value):
        raise ValueError("Failed to reproduce detection")
    # Secondary diagnostic after an exact replay. A disabled compatibility
    # check must leave the modern frame and transform search unchanged.
    with patch(
        "swarmauri_watermark_hybrid.HybridWatermark.crc_hqx", return_value=-1
    ):
        requires_legacy = codec.extract(img) is None
    return dict(
        requires_legacy=requires_legacy,
        shard=shard,
        row=index,
        sha256=digest,
        provider=name,
        payload=value,
        native=codec._read(img) == bytes.fromhex(value),
    )


def controls(kind, count, rows):
    ids = []
    hits = []
    manifest = []
    if kind == "draw":
        categories = (ROOT / "categories.txt").read_text().splitlines()
    for i in range(count):
        path = ROOT / f"{kind}-{i:03}.json"
        result = json.loads(path.read_text())
        hashes = path.with_suffix(".ids").read_bytes()
        if len(hashes) != rows * 32:
            raise ValueError(f"Incomplete outputs for {path}")
        ids.append(hashes)
        if kind == "draw":
            result["category"] = categories[i]
            if result["index"] != i:
                raise ValueError("Unexpected category")
            raw = (ROOT / f"{i:03}.bin").read_bytes()
            if hashlib.sha256(raw).hexdigest() != result["source_sha256"]:
                raise ValueError("Input changed")
        for hit in result["hits"]:
            slot = hit[0] % rows
            if hashes[slot * 32 : (slot + 1) * 32].hex() != hit[1]:
                raise ValueError("Unmatched digest")
            hits.append(replay(kind, i, hit))
        manifest.append(
            dict(
                shard=i,
                rendered_ids_sha256=hashlib.sha256(hashes).hexdigest(),
                **result,
            )
        )
    unique = int(DistinctImageCountMeasurement()(b"".join(ids)))
    (OUT / f"{kind}-shards.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    return dict(
        rows=count * rows,
        distinct=unique,
        hits=hits,
        rates={
            name: bounds(
                len({h["sha256"] for h in hits if h["provider"] == name}),
                unique,
            )
            for name in NAMES
        },
    )


def photos():
    rows = []
    for i in range(200):
        chunk = json.loads((ROOT / f"photo-{i:03}.json").read_text())
        if len(chunk) != 25:
            raise ValueError("Incomplete COCO shard")
        rows.extend(chunk)
    if len({row["file"] for row in rows}) != 5000:
        raise ValueError("Duplicate source file")
    raw = json.dumps(rows, separators=(",", ":")).encode()
    (OUT / "coco-trials.json.gz").write_bytes(gzip.compress(raw, mtime=0))
    unique = int(
        DistinctImageCountMeasurement()(bytes.fromhex(r["sha"]) for r in rows)
    )
    scores = {}
    for provider in NAMES:
        results = [r[provider] for r in rows]
        stats = {}
        for key in results[0]:
            values = [r[key] for r in results]
            if key in ("psnr", "ssim"):
                stats[key] = dict(
                    mean=mean(values),
                    p05=percentile(values, 5),
                    at_target=at_target(key, values),
                )
            elif key == "negative":
                stats[key] = bounds(
                    len({r["sha"] for r in rows if r[provider]["negative"]}),
                    unique,
                )
            else:
                stats[key] = recovery(zip(rows, values))
        scores[provider] = stats
    return dict(rows=len(rows), distinct=unique, scores=scores)


def crop_diagnostic():
    rows = json.loads((ROOT / "crop.json").read_text())
    if len(rows) != 250 or len({r["file"] for r in rows}) != 250:
        raise ValueError("Missing diagnostic results")
    raw = json.dumps(rows, separators=(",", ":")).encode()
    (OUT / "crop-trials.json.gz").write_bytes(gzip.compress(raw, mtime=0))
    return {
        name: {
            key: successes(r[name][key] for r in rows) for key in rows[0][name]
        }
        for name in NAMES
    }


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    from independent import fingerprint

    versions = {
        n: version(n)
        for n in [
            "numpy",
            "pillow",
            "scipy",
            "scikit-image",
            "reedsolo",
            "swarmauri_watermark_hybrid",
            "swarmauri_watermark_neural",
            "swarmauri_base",
        ]
    }
    digests = fingerprint()
    summary = dict(
        python=platform.python_version(),
        versions=versions,
        sources=digests,
        cifar=controls("cifar", 60, 1000),
        coco=photos(),
        crop_diagnostic=crop_diagnostic(),
        quickdraw=controls("draw", 345, 11300),
    )
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
