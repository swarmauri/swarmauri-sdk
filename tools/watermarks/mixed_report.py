"""Export aggregate results from a mixed throughput pilot without photo IDs."""

import argparse
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def report(db):
    config = json.loads(
        db.execute("SELECT config FROM settings").fetchone()[0]
    )
    rows = db.execute(
        "SELECT attempted,accepted,elapsed FROM windows ORDER BY attempted"
    ).fetchall()
    if not rows or rows[-1][0] != config["count"]:
        raise ValueError("Incomplete pilot")
    n, accepted, elapsed = rows[-1]
    previous = (0, 0, 0.0)
    windows = []
    for row in rows:
        windows.append((row[1] - previous[1]) / (row[2] - previous[2]))
        previous = row
    sources = {}
    contributors = set()
    for uid, w, h, hybrid, neural, size in db.execute(
        "SELECT uid,w,h,hybrid,neural,bytes FROM samples "
        "JOIN attempts USING(uid)"
    ):
        source = uid.split("/")[0]
        if source == "inat":
            contributors.add(uid.split("/")[-1])
        stats = sources.setdefault(
            source,
            dict(
                images=0,
                pixels=0,
                bytes=0,
                megapixel_or_larger=0,
                hybrid_hits=0,
                neural_hits=0,
            ),
        )
        stats["images"] += 1
        stats["pixels"] += w * h
        stats["bytes"] += size
        stats["megapixel_or_larger"] += w * h >= 1000000
        stats["hybrid_hits"] += hybrid is not None
        stats["neural_hits"] += neural is not None
    if sum(s["images"] for s in sources.values()) != accepted:
        raise ValueError("Sample count mismatch")
    scoring = None
    if db.execute(
        "SELECT 1 FROM sqlite_master WHERE name='timing'"
    ).fetchone():
        scoring = db.execute(
            "SELECT sum(worker_seconds) FROM timing"
        ).fetchone()[0]
    result = dict(
        config=config,
        attempts=n,
        accepted=accepted,
        elapsed_seconds=elapsed,
        images_per_second=accepted / elapsed,
        per_100_attempt_rates=windows,
        worker_scoring_fraction=scoring / (elapsed * config["workers"])
        if scoring
        else None,
        inat_contributors=len(contributors),
        sources=sources,
        mean_pixels=sum(s["pixels"] for s in sources.values()) / accepted,
        states=dict(
            db.execute("SELECT state,count(*) FROM attempts GROUP BY state")
        ),
    )
    tables = {
        name
        for (name,) in db.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
    }
    if "audit" in tables:
        result["cpu_replays"] = db.execute(
            "SELECT replays FROM audit"
        ).fetchone()[0]
    if "stages" in tables:
        result["stage_seconds"] = dict(db.execute("SELECT * FROM stages"))
    return result


def compare(db, baseline):
    """Compare exclusions, decoded identities and both payloads."""
    db.execute(
        "ATTACH DATABASE ? AS baseline",
        ((baseline / "pilot.sqlite").resolve().as_uri() + "?mode=ro",),
    )
    return {
        table: sum(
            db.execute(
                f"SELECT count(*) FROM (SELECT * FROM {a}.{table} "
                f"EXCEPT SELECT * FROM {b}.{table})"
            ).fetchone()[0]
            for a, b in (("main", "baseline"), ("baseline", "main"))
        )
        for table in ("attempts", "samples")
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    with closing(
        sqlite3.connect(
            (args.folder / "pilot.sqlite").resolve().as_uri() + "?mode=ro",
            uri=True,
        )
    ) as db:
        result = report(db)
        if args.baseline:
            result["symmetric_row_differences"] = compare(db, args.baseline)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(result["images_per_second"], result["worker_scoring_fraction"])
