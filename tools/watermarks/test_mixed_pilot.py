"""Source and accounting controls for the native-size mixed pilot."""

from unittest.mock import patch
import os
import sqlite3

from mixed_report import report

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    import mixed_pilot as mixed


def test_eligibility():
    rows = [
        "x\t20\tobs\t3\tjpg\tCC-BY\t224\t550\t0",
        "x\t21\tobs\t3\tjpg\tCC-BY\t224\t550\t0",
        "x\t22\tz\t3\tjpg\tCC0\t2048\t2048\t0",
        "x\t23\tu\t3\tjpg\tCC0\t2048\t2049\t0",
        "x\t24\tm\t3\tjpg\tCC0\t223\t224\t0",
        "x\t25\tn\t3\tjpg\tCC-BY-NC\t224\t550\t0",
        "x\t26\ta\t3\tjpg\tCC0\t224\t550\t1",
    ]
    assert [e[0] for e in mixed.naturalists(rows)] == ["20", "22"]


def test_observer_cap():
    rows = [(i, i, i % 5, 224, 224) for i in range(200)]
    out = list(mixed.select(rows, 400))
    assert len(out) == 10
    assert out == list(mixed.select(rows, 400))


def test_mix(monkeypatch):
    monkeypatch.setattr(
        mixed,
        "stream",
        lambda n, *_: ((f"coco{i}", b"data", None) for i in range(n)),
    )
    monkeypatch.setattr(mixed, "fetch", lambda entry: (entry, b"jpg", None))
    items = list(mixed.inputs(list(range(35)), 35))
    assert [entry[0] for entry in items[::17]] == ["coco0", "coco1", "coco2"]
    assert len(items) == 35


def test_accounting():
    with sqlite3.connect(":memory:") as db:
        mixed.native.setup(db, {"workers": 2, "count": 3})
        db.execute("CREATE TABLE windows(attempted,accepted,elapsed)")
        db.execute("CREATE TABLE timing(uid,worker_seconds)")
        db.execute("INSERT INTO windows VALUES(3,1,2)")
        db.execute("INSERT INTO timing VALUES('a',3)")
        for name in ("inat/1/2/3", "train2017/f.jpg"):
            mixed.native.save(db, name, "ok", 4, ("d", 500, 500, None, "ff"))
        mixed.native.save(db, "excluded", "changed_dimensions", 0, None)
        result = report(db)
        assert result["worker_scoring_fraction"] == 0.75
        assert result["images_per_second"] == 0.5
        assert result["sources"]["inat"]["neural_hits"] == 1
        assert result["states"]["duplicate"] == 1
