"""Checks for score adapters and saved benchmark compatibility."""

import gzip
from io import BytesIO
import json
import os
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from PIL import Image, ImageOps
import pytest

import benchmark
import visible
from scoring import recovery, at_target

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    import independent
    from replay import compare


def test_recovery_partitions():
    rows = [({"id": "ab"}, value) for value in ("ab", None, "ff", "ab")]
    assert recovery(rows) == dict(correct=2, wrong=1, miss=1, ratio=0.5)
    assert at_target("psnr", [39, 40, 41]) == 2
    assert at_target("ssim", [0.97, 0.98, 0.99]) == 2


@pytest.mark.parametrize(
    "codec", ["HybridWatermark", "NeuralWatermark", "TrustMarkReference"]
)
def test_saved_scores(codec):
    saved = json.loads(
        Path(benchmark.__file__).with_name("results.json").read_text()
    )
    for split in ("development", "holdout"):
        data = saved[codec][split]
        compare(data, benchmark.summarize(data["rows"]))


def test_fresh_photo():
    archive = independent.ROOT / "val2017.zip"
    if not archive.exists():
        pytest.skip("Set WM_DATA to the COCO data directory")

    def first(name):
        return json.loads(gzip.decompress((visible.OUT / name).read_bytes()))[
            0
        ]

    expected = first("coco-trials.json.gz")
    name = expected["file"]
    with ZipFile(archive) as z, Image.open(BytesIO(z.read(name))) as im:
        src = ImageOps.fit(
            im.convert("RGB"), (320, 320), method=Image.Resampling.LANCZOS
        )
    actual = independent.photo_row(name, src)
    # The new search may recover a previously missed ID.
    for codec in independent.CODECS:
        before, after = expected[codec.type], actual[codec.type]
        for key, value in before.items():
            if value is None:
                assert after[key] in (None, expected["id"])
                before[key] = after[key]
    compare(expected, actual)
    saved = first("visible-trials.json.gz")
    actual = visible.trial([(name, expected["sha"])])[0]
    for mode in visible.MODES:
        assert actual[mode].pop("render_ms") > 0
        saved[mode].pop("render_ms")
    compare(saved, actual)


def test_extended_observations():
    pytest.importorskip("rapidocr_onnxruntime")
    pytest.importorskip("torch")
    from extended import summarize

    report = json.loads((visible.OUT / "extended.json").read_text())
    for codec in independent.CODECS:
        data = report[codec.type]
        compare(data, summarize(data["rows"]))
        assert data["scores"]["cross_platform"] is None
        assert data["negative"]["conclusion"] == "inconclusive"
        assert data["assessments"][-1]["status"] == "fail"

        with pytest.raises(ValueError, match="distinct platforms"):
            import platform

            summarize(data["rows"], (platform.system(), data["rows"]))
        with pytest.raises(ValueError, match="Mismatched comparison inputs"):
            summarize(data["rows"], ("other", list(reversed(data["rows"]))))


def test_full_evidence():
    import hashlib
    from full_report import LABELS, tables

    report = json.loads((visible.OUT / "full.json").read_text())
    compressed = (visible.OUT / "full-trials.json.gz").read_bytes()
    assert hashlib.sha256(compressed).hexdigest() == report["trials_sha256"]
    observations = json.loads(gzip.decompress(compressed))
    assert report["images"] == 5000
    assert report["trials"] == 210000
    assert len(list(tables(report))) > len(LABELS)
    assert set(observations["visible"]) == set(visible.MODES)
    baseline = json.loads(
        gzip.decompress((visible.OUT / "coco-trials.json.gz").read_bytes())
    )
    for mode, rows in observations["visible"].items():
        assert [r["file"] for r in rows] == [r["file"] for r in baseline]
        for field in rows[0]["scores"]:
            assert report["visible"][mode]["scores"][field] == pytest.approx(
                sum(r["scores"][field] for r in rows) / 5000
            )
    for codec in independent.CODECS:
        rows = observations["paired"][codec.type]
        assert [(r["file"], r["sha"], r["payload"]) for r in rows] == [
            (r["file"], r["sha"], r["id"]) for r in baseline
        ]
        assert all(len(r["capture"]) == 64 for r in rows)
        for key in LABELS:
            compare(
                report[codec.type]["counts"][key],
                recovery(((r, r["attacks"][key]) for r in rows), "payload"),
            )
