"""Warm end-to-end throughput gate for mixed, native-size controls."""

import argparse
from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import closing
import gzip
import http.client
from io import BytesIO
import multiprocessing
import random
from itertools import islice
from pathlib import Path
import sqlite3
import threading
from time import perf_counter, sleep
from urllib.request import urlopen, Request
from zipfile import ZipFile

from PIL import Image, UnidentifiedImageError
import native_controls as native
from throughput import warmup, score
from stream_coco import stream

HOST = "inaturalist-open-data.s3.amazonaws.com"
LOCAL = threading.local()
LIMIT = 32 * 1024**2


def naturalists(rows):
    seen = set()
    for row in rows:
        _, photo, observation, observer, ext, license_id, w, h, pos = (
            row.strip("\n").split("\t")
        )
        if (
            pos != "0"
            or ext != "jpg"
            or license_id not in ("CC0", "CC-BY")
            or not w.isdigit()
            or not h.isdigit()
            or not photo.isdigit()
            or observation in seen
        ):
            continue
        w, h = int(w), int(h)
        if min(w, h) < 224 or w * h > native.EXTENDED:
            continue
        seen.add(observation)
        yield photo, observation, observer, w, h


def select(records, count):
    candidates = list(islice(records, 150000))
    random.Random(703).shuffle(candidates)
    usage = Counter()
    for entry in candidates:
        observer = entry[2]
        if usage[observer] >= max(1, count // 200):
            continue
        usage[observer] += 1
        yield entry


def manifest(path, count):
    if path.exists():
        return
    req = Request(
        f"https://{HOST}/photos.csv.gz", headers={"Range": "bytes=0-134217727"}
    )
    with (
        urlopen(req, timeout=60) as response,
        gzip.GzipFile(fileobj=response) as f,
    ):
        next(f)
        records = select(naturalists(line.decode() for line in f), count)
        with path.with_suffix(".tmp").open("w") as out:
            for _ in range(count):
                print(*next(records), file=out)
    path.with_suffix(".tmp").replace(path)


def fetch(entry):
    photo, observation, observer, w, h = entry.split()
    uid = f"inat/{photo}/{observation}/{observer}"
    for attempt in range(3):
        if not hasattr(LOCAL, "conn"):
            LOCAL.conn = http.client.HTTPSConnection(HOST, timeout=20)
        try:
            LOCAL.conn.request("GET", f"/photos/{int(photo)}/original.jpg")
            with LOCAL.conn.getresponse() as r:
                raw = r.read(LIMIT + 1)
                if r.status in (429, 500, 502, 503, 504):
                    raise OSError(r.status)
                if r.status != 200:
                    return uid, None, f"http_{r.status}"
                if len(raw) > LIMIT:
                    raise ValueError("Encoded image exceeds limit")
                with Image.open(BytesIO(raw)) as img:
                    if img.size != (int(w), int(h)):
                        return uid, None, "changed_dimensions"
                return uid, raw, None
        except UnidentifiedImageError:
            return uid, None, "invalid"
        except (OSError, http.client.HTTPException):
            LOCAL.conn.close()
            del LOCAL.conn
            if attempt == 2:
                return uid, None, "unavailable"
            sleep(2**attempt)


def inputs(records, count, connections=16):
    # One COCO image per 17 attempts allows both splits to last 3.7M trials.
    n = (count + 16) // 17
    coco = stream(n, 0, {})
    with ThreadPoolExecutor(connections) as downloads:
        pending = deque()
        rows = islice(records, count - n)

        def fill():
            while (
                len(pending) < 3 * connections
                and (entry := next(rows, None)) is not None
            ):
                pending.append(downloads.submit(fetch, entry))

        fill()
        for i in range(count):
            if i % 17 == 0:
                name, raw, _ = next(coco)
                yield name, raw, None
            else:
                yield pending.popleft().result()
                fill()


def examine(item):
    name, raw, error = item
    if error:
        return (name, error, 0, None), 0.0
    start = perf_counter()
    return score((raw, name, "cuda")), perf_counter() - start


def execute(args):
    path = args.folder
    path.mkdir(parents=True, exist_ok=True)
    index = path / "manifest.txt"
    manifest(index, args.count)
    records = index.read_text().splitlines()
    if len(records) < args.count:
        raise ValueError("Insufficient metadata")
    with ZipFile(args.warmup) as z:
        sample = next(n for n in sorted(z.namelist()) if n.endswith(".jpg"))
    barrier = multiprocessing.Barrier(args.workers)
    with (
        closing(sqlite3.connect(path / "pilot.sqlite")) as db,
        ProcessPoolExecutor(
            args.workers,
            initializer=warmup,
            initargs=((args.warmup, sample, "cuda"), barrier),
        ) as pool,
    ):
        native.setup(
            db,
            dict(
                engine="cuda",
                workers=args.workers,
                count=args.count,
                manifest=native.digest_file(index),
                providers=native.fingerprint(),
            ),
        )
        db.execute(
            "CREATE TABLE windows(attempted INTEGER,accepted INTEGER,"
            "elapsed REAL,rate REAL)"
        )
        db.execute(
            "CREATE TABLE timing(uid TEXT PRIMARY KEY, worker_seconds REAL)"
        )
        list(pool.map(score, [(args.warmup, sample, "cuda")] * args.workers))
        accepted = 0
        done = 0
        start = perf_counter()
        pending = deque()
        states = Counter()

        def commit():
            nonlocal done, accepted
            row, duration = pending.popleft().result()
            db.execute("INSERT INTO timing VALUES(?,?)", (row[0], duration))
            done += 1
            accepted += native.save(db, *row)
            states[row[1]] += 1
            if row[3] and any(x is not None for x in row[3][3:]):
                print("DETECTION", row, flush=True)
            if done % 100 == 0 or done == args.count:
                db.commit()
                elapsed = perf_counter() - start
                db.execute(
                    "INSERT INTO windows VALUES(?,?,?,?)",
                    (done, accepted, elapsed, accepted / elapsed),
                )
                db.commit()
                print(
                    done,
                    accepted,
                    round(elapsed, 2),
                    round(accepted / elapsed, 2),
                    flush=True,
                )

        for item in inputs(records, args.count):
            pending.append(pool.submit(examine, item))
            if len(pending) >= args.workers * 5:
                commit()
        while pending:
            commit()
        print(
            states,
            db.execute(
                "SELECT substr(uid,1,4),count(*),avg(w*h),sum(w*h>=1000000),"
                "count(hybrid),count(neural) FROM samples GROUP BY 1"
            ).fetchall(),
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("warmup")
    parser.add_argument("--workers", type=int, default=15)
    parser.add_argument("--count", type=int, default=600)
    execute(parser.parse_args())
