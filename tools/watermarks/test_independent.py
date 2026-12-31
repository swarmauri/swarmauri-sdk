"""Test statistical decisions and frozen transformation semantics."""

import os
import json
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import pytest
from PIL import Image

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    from independent import transforms
    from independent_report import bounds


def test_joint_upper_limit():
    assert bounds(0, 3688877)["upper_ppm"] > 1
    assert bounds(0, 3688878)["upper_ppm"] < 1
    assert bounds(0, 60000)["conclusion"] == "inconclusive"
    assert bounds(2, 60000)["lower_ppm"] == pytest.approx(4.0368468)
    assert bounds(2, 60000)["conclusion"] == "above"
    assert bounds(1, 3898500)["conclusion"] == "inconclusive"
    with pytest.raises(ValueError):
        bounds(0, 0)


def test_rendering():
    im = Image.new("RGB", (320, 320), "gray")
    variants = dict(transforms(im))
    assert len(variants) == 10
    assert variants["crop75_jpeg70"].size == (240, 320)
    assert variants["crop75_resize75_jpeg85"].size == (180, 240)
    assert variants["rotate90_half_jpeg85"].size == (160, 160)
    assert variants["original"].tobytes() == im.tobytes()


def test_updated_control_evidence():
    root = Path(__file__).parent / "evidence" / "updated-controls"
    report = json.loads((root / "summary.json").read_bytes())
    for name, expected in report["artifacts"].items():
        assert sha256((root / name).read_bytes()).hexdigest() == expected
    for corpus in ("quickdraw", "cifar", "coco"):
        data = report[corpus]
        for name, rate in data["rates"].items():
            hits = {h["sha256"] for h in data["hits"] if h["provider"] == name}
            computed = bounds(len(hits), data["distinct"])
            assert computed["conclusion"] == rate["conclusion"]
            for field in ("n", "positive", "ppm", "lower_ppm", "upper_ppm"):
                assert computed[field] == pytest.approx(rate[field])
