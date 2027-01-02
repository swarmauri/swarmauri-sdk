"""Audit fresh benchmark outputs, identities and exact confidence limits."""

import argparse
import gzip
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from scipy.stats import binomtest
from swarmauri_measurement_distinctimagecount import (
    DistinctImageCountMeasurement,
)
import independent_report
from false_positives import DATA, NAMES, OUT, fingerprint, photo, independent
from scoring import bounds


def read(path):
    return json.loads(path.read_bytes())


def verify_bounds(rate):
    """Independently invert binomial tests, including 0 and n endpoints."""
    interval = binomtest(rate["positive"], rate["n"]).proportion_ci(
        confidence_level=0.95, method="exact"
    )
    for actual, expected in [
        (rate["lower_ppm"], interval.low),
        (rate["upper_ppm"], interval.high),
    ]:
        if not isclose(actual / 1e6, expected, abs_tol=1e-12):
            raise ValueError("Inconsistent confidence limits")


def controls(folder, output, kind, count, rows):
    with (
        patch.object(independent_report, "ROOT", folder),
        patch.object(independent_report, "OUT", output),
    ):
        results = independent_report.controls(kind, count, rows)
    name = f"{kind}-shards.json"
    earlier = read(OUT / name)
    current = read(output / name)
    fields = ["shard", "rendered_ids_sha256"]
    if kind == "draw":
        fields += ["index", "source_sha256", "category"]
    for a, b in zip(earlier, current, strict=True):
        if any(a[k] != b[k] for k in fields):
            raise ValueError(f"Input mismatch in {kind} shard {b['shard']}")
    return results


def coco(folder, output):
    rows = []
    for index in range(100):
        shard = read(folder / f"coco-{index:03}.json")
        if len(shard) != 50:
            raise ValueError("Incomplete COCO batch")
        rows.extend(shard)
    baseline = json.loads(
        gzip.decompress((OUT / "coco-trials.json.gz").read_bytes())
    )
    hits = []
    with ZipFile(DATA / "val2017.zip") as z:
        for old, row in zip(baseline, rows, strict=True):
            if (row["file"], row["sha"]) != (old["file"], old["sha"]) or set(
                row["outputs"]
            ) != set(NAMES):
                raise ValueError("COCO identity mismatch")
            for codec in independent.CODECS:
                value = row["outputs"][codec.type]
                if value is not None:
                    image = photo(z, row["file"])
                    if sha256(image.tobytes()).hexdigest() != row[
                        "sha"
                    ] or codec.extract(image) != bytes.fromhex(value):
                        raise ValueError("Unreproducible COCO hit")
                    hits.append(
                        dict(
                            file=row["file"],
                            sha256=row["sha"],
                            provider=codec.type,
                            payload=value,
                        )
                    )
    n = int(
        DistinctImageCountMeasurement()(bytes.fromhex(r["sha"]) for r in rows)
    )
    (output / "coco.json.gz").write_bytes(
        gzip.compress(
            json.dumps(rows, separators=(",", ":")).encode(), mtime=0
        )
    )
    return dict(
        rows=len(rows),
        distinct=n,
        hits=hits,
        rates={
            k: bounds(
                len({h["sha256"] for h in hits if h["provider"] == k}), n
            )
            for k in NAMES
        },
    )


def report(folder, output):
    run = read(folder / "complete.json")
    sources = fingerprint()
    if run["sources"] != sources:
        raise ValueError("Provider sources changed")
    output.mkdir(exist_ok=True, parents=True)
    result = dict(
        run=run,
        target_ppm=1,
        one_sided_confidence=0.975,
        cifar=controls(folder, output, "cifar", 60, 1000),
        coco=coco(folder, output),
        quickdraw=controls(folder, output, "draw", 345, 11300),
    )
    for name in ("quickdraw", "cifar", "coco"):
        data = result[name]
        for k, rate in data["rates"].items():
            verify_bounds(rate)
            print(name, k, rate)
    result["artifacts"] = {
        f: sha256((output / f).read_bytes()).hexdigest()
        for f in ("cifar-shards.json", "draw-shards.json", "coco.json.gz")
    }
    (output / "summary.json").write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "--output", type=Path, required=True
    )
    args = parser.parse_args()
    report(args.folder, args.output)
