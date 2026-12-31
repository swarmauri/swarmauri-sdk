"""Re-score saved observations without modifying the original reports."""

import gzip
import json
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import benchmark
import visible
import independent_report as report
from swarmauri_watermark_hybrid import HybridWatermark


def compare(a, b, path="report"):
    if isinstance(a, dict):
        assert a.keys() == b.keys(), (path, a.keys() ^ b.keys())
        for k in a:
            compare(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, f"{path}.{i}")
    elif isinstance(a, float):
        assert isclose(a, b, abs_tol=1e-12, rel_tol=1e-12), (path, a, b)
    else:
        assert a == b and type(a) is type(b), (path, a, b)


def replay():
    root = report.OUT
    saved = json.loads((root.parent / "results.json").read_text())
    compare(saved["targets"], benchmark.TARGETS)
    for name, entry in saved.items():
        if isinstance(entry, dict) and "holdout" in entry:
            for split, data in entry.items():
                compare(
                    data, benchmark.summarize(data["rows"]), name + "." + split
                )
            print(name, "matched")
    rows = json.loads(
        gzip.decompress((root / "visible-trials.json.gz").read_bytes())
    )
    saved = json.loads((root / "visible.json").read_text())
    compare(saved["modes"], visible.summarize(rows)["modes"])
    print("Visible matched", len(rows), "images")
    saved = json.loads((root / "summary.json").read_text())
    # The historical run predates the stricter default reader.
    historical = (HybridWatermark(legacy_crc16=True), report.CODECS[1])
    with (
        TemporaryDirectory() as tmp,
        patch.object(report, "OUT", Path(tmp)),
        patch.object(report, "CODECS", historical),
    ):
        compare(saved["coco"], report.photos())
        compare(saved["crop_diagnostic"], report.crop_diagnostic())
        compare(saved["cifar"], report.controls("cifar", 60, 1000))
        compare(saved["quickdraw"], report.controls("draw", 345, 11300))
    print("COCO, crop diagnostics, CIFAR and QuickDraw matched")


if __name__ == "__main__":
    replay()
