"""Native control selection, accounting and resumability."""

import os
import sqlite3
from io import BytesIO
from unittest.mock import patch

import pytest
from PIL import Image

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    from native_controls import setup, save, stats, EXTENDED
    from wit_controls import candidate, score


def test_native_candidate():
    row = dict(
        image_url="https://upload.wikimedia.org/wikipedia/commons/a/ab/test.jpg",
        original_width="640",
        original_height="512",
    )
    assert candidate(row)[2:] == (640, 512)
    assert not candidate(dict(row, original_width="223"))
    assert not candidate(dict(row, original_width="8193"))
    for url in (
        "https://example.com/a.jpg",
        row["image_url"].replace("/a/ab", "/thumb/a/ab"),
    ):
        assert not candidate(dict(row, image_url=url))


def test_native_dimensions():
    raw = BytesIO()
    Image.new("RGB", (235, 307), "green").save(raw, "PNG")
    assert score(raw.getvalue(), 307, 235) == ("changed_dimensions", None)
    state, obs = score(raw.getvalue(), 235, 307)
    assert state == "ok"
    assert obs[1:] == (235, 307, None, None)


def test_checkpoint(tmp_path):
    path = tmp_path / "run.sqlite"
    db = sqlite3.connect(path)
    setup(db, {"profile": "modern"})
    with db:
        for i in range(2):
            assert save(
                db, str(i), "ok", 100, ("same", 224, 300, None, "")
            ) == (i == 0)
        assert not save(db, "x", "invalid", 100, None)
    db.close()
    db = sqlite3.connect(path)
    setup(db, {"profile": "modern"})
    result = stats(db, f"w*h<={EXTENDED}")
    assert result["n"] == 1 and not result["target_met"]
    assert result["rates"]["NeuralWatermark"]["positive"] == 1
    with pytest.raises(ValueError):
        setup(db, {"profile": "legacy"})
    db.close()
