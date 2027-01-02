"""Resumable original-size controls. Retain digests and scores only."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
import csv
import gzip
from hashlib import sha256
from importlib.metadata import version
from io import BytesIO
from itertools import islice
import json
from pathlib import Path
import sqlite3
from time import perf_counter
from zipfile import ZipFile
from PIL import Image, UnidentifiedImageError
from false_positives import independent, fingerprint, now, NAMES
from scoring import bounds

TARGET = 3_700_000
EXTENDED = 2048**2


def digest_file(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024**2), b""):
            h.update(chunk)
    return h.hexdigest()


def observe(raw, ceiling, engine="reference"):
    with Image.open(BytesIO(raw)) as img:
        w, h = img.size
        if min(w, h) < 224:
            return "small", None
        if w * h > ceiling:
            return "large", None
        rgb = img.convert("RGB")
    digest = sha256(f"RGB:{w}:{h}:".encode())
    digest.update(rgb.tobytes())
    results = []
    if engine == "reference":
        hits = tuple(c.extract(rgb) for c in independent.CODECS)
    elif engine in ("paired", "cuda"):
        from paired import paired

        hits = paired(rgb, independent.CODECS, cuda=engine == "cuda")
    else:
        raise ValueError(engine)
    for codec, payload in zip(independent.CODECS, hits, strict=True):
        if payload is not None and codec.extract(rgb) != payload:
            raise ValueError("Non-reproducible detection")
        results.append(None if payload is None else payload.hex())
    return "ok", (digest.hexdigest(), w, h, *results)


def worker(job):
    source, record, ceiling = job
    uid, location = record
    try:
        archive, filename = location
        with ZipFile(archive) as z:
            raw = z.read(filename)
    except (OSError, ValueError) as exc:
        return (
            uid,
            "fetch_" + str(getattr(exc, "code", type(exc).__name__)),
            0,
            None,
        )
    try:
        state, values = observe(raw, ceiling)
    except (UnidentifiedImageError, Image.DecompressionBombError):
        return uid, "invalid", len(raw), None
    return uid, state, len(raw), values


def manifest(source, path):
    if source == "coco":
        with ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if name.endswith(".jpg"):
                    yield name, (path, name)


def setup(db, identity):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY,config TEXT);
    CREATE TABLE IF NOT EXISTS attempts (
        uid TEXT PRIMARY KEY, state TEXT, bytes INTEGER);
    CREATE TABLE IF NOT EXISTS samples (
        digest TEXT PRIMARY KEY, uid TEXT UNIQUE, w INTEGER,h INTEGER,
        hybrid TEXT,neural TEXT);
    """)
    db.execute(
        "INSERT OR IGNORE INTO settings VALUES(1,?)",
        (json.dumps(identity, sort_keys=True),),
    )
    if (
        json.loads(db.execute("SELECT config FROM settings").fetchone()[0])
        != identity
    ):
        raise ValueError(
            "Input, runtime or detector changed. Choose a fresh cache."
        )
    db.commit()


def save(db, uid, state, amount, values):
    if state == "ok":
        digest, w, h, a, b = values
        cur = db.execute(
            "INSERT OR IGNORE INTO samples VALUES(?,?,?,?,?,?)",
            (digest, uid, w, h, a, b),
        )
        if not cur.rowcount:
            state = "duplicate"
    db.execute("INSERT INTO attempts VALUES(?,?,?)", (uid, state, amount))
    return state == "ok"


def stats(db, condition):
    n, a, b = db.execute(
        "SELECT count(*),count(hybrid),count(neural) FROM samples WHERE "
        + condition
    ).fetchone()
    return dict(
        n=n,
        target_met=n >= TARGET
        and all(bounds(x, n)["conclusion"] == "below" for x in (a, b)),
        rates={k: bounds(x, n) for k, x in zip(NAMES, (a, b))} if n else {},
    )


def report(db, dest, identity):
    result = dict(
        config=identity,
        created=now(),
        attempts=dict(
            db.execute("SELECT state,count(*) FROM attempts GROUP BY state")
        ),
        bytes=db.execute("SELECT sum(bytes) FROM attempts").fetchone()[0],
        all=stats(db, "1"),
        expanded=stats(db, f"w*h<={EXTENDED}"),
        larger=stats(db, f"w*h>{EXTENDED}"),
    )
    with gzip.open(
        dest / "observations.csv.gz", "wt", encoding="utf8", newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow(["rgb_sha256", "id", "width", "height", *NAMES])
        writer.writerows(db.execute("SELECT * FROM samples ORDER BY rowid"))
    result["observations_sha256"] = digest_file(dest / "observations.csv.gz")
    (dest / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["all"]), result["attempts"], flush=True)


def run(args):
    args.cache.mkdir(exist_ok=True, parents=True)
    identity = dict(
        source=args.source,
        input_sha256=digest_file(args.input),
        minimum_side=224,
        max_pixels=args.max_pixels,
        profiles={
            c.type: {
                k: getattr(c, k)
                for k in (
                    "geometry",
                    "payload_bytes",
                    "parity_bytes",
                    "legacy_crc16",
                    "strength",
                    "adaptive",
                )
            }
            for c in independent.CODECS
        },
        versions={
            n: version(n) for n in ("pillow", "scipy", "numpy", "reedsolo")
        },
        providers=fingerprint(),
    )
    with closing(sqlite3.connect(args.cache / "run.sqlite")) as db:
        setup(db, identity)
        count = db.execute("SELECT count(*) FROM samples").fetchone()[0]
        stream = (
            r
            for r in manifest(args.source, args.input)
            if not db.execute(
                "SELECT 1 FROM attempts WHERE uid=?", (r[0],)
            ).fetchone()
        )
        if args.max_attempts:
            stream = islice(stream, args.max_attempts)
        start = perf_counter()
        done = 0
        print(now(), "starting", count, flush=True)
        with ProcessPoolExecutor(args.workers) as pool:
            while count < args.target:
                batch = list(
                    islice(stream, min(args.target - count, args.workers * 4))
                )
                if not batch:
                    break
                with db:
                    for observation in pool.map(
                        worker,
                        ((args.source, r, args.max_pixels) for r in batch),
                    ):
                        count += save(db, *observation)
                        done += 1
                if done % 500 < len(batch):
                    print(
                        now(),
                        done,
                        count,
                        round(perf_counter() - start, 2),
                        flush=True,
                    )
        if identity["providers"] != fingerprint():
            raise ValueError("Provider changed")
        report(db, args.cache, identity)
        print(
            now(),
            "finished",
            done,
            count,
            round(perf_counter() - start, 2),
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", choices=["coco"])
    parser.add_argument("input", type=Path)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--target", type=int, default=TARGET)
    parser.add_argument("--max-attempts", type=int)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--max-pixels", type=int, default=24_000_000)
    run(parser.parse_args())
