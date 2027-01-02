"""Checkpoint boundaries, duplicate handling and source continuity."""

import os
import sqlite3
from unittest.mock import patch
import pytest

with patch.dict(os.environ, {"WM_DATA": os.environ.get("WM_DATA", ".")}):
    import mixed_full as runner
    from mixed_index import candidates


def test_resume_and_rollback(tmp_path):
    db = sqlite3.connect(tmp_path / "run.sqlite")
    config = {"accelerator": "cuda"}
    state = runner.restore(db, config)
    assert runner.record(
        db,
        state,
        (("a", "inat", 1), "ok", 3, ("digest", 224, 224, "aa", None)),
    )
    runner.checkpoint(db, tmp_path, state)
    runner.record(
        db, state, (("b", "inat", 2), "ok", 3, ("other", 224, 224, None, "xx"))
    )
    db.close()
    db = sqlite3.connect(tmp_path / "run.sqlite")
    state = runner.restore(db, config)
    assert state["attempts"] == state["accepted"] == state["hybrid"] == 1
    assert state["neural"] == 0 and state["inat"] == 1
    runner.record(
        db,
        state,
        (("b", "inat", 2), "ok", 3, ("digest", 224, 224, "aa", None)),
    )
    runner.record(
        db,
        state,
        (("c", "train", runner.START["train"] + 1), "small", 100, None),
    )
    runner.checkpoint(db, tmp_path, state)
    assert runner.restore(db, config)["accepted"] == 1
    assert db.execute(
        "select state from attempts where uid='b'"
    ).fetchone() == ("duplicate",)
    with pytest.raises(ValueError, match="gap"):
        runner.record(db, state, (("x", "inat", 5), "invalid", 0, None))
    with pytest.raises(ValueError, match="changed"):
        runner.restore(db, {"accelerator": "other"})
    db.close()


def test_metadata_exclusions():
    rows = [
        b"a\t10\told\t7\tjpg\tCC0\t300\t224\t0",
        b"a\t11\tnew\t8\tjpg\tCC-BY\t224\t300\t0",
        b"a\t12\tother\t8\tjpg\tCC-BY\t224\t300\t1",
    ]
    assert list(candidates(rows, {b"old"})) == [(11, "new", 8, 224, 300)]
