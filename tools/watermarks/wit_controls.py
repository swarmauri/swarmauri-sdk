"""Stream WIT original files, keeping only a local audit database."""

import argparse
from collections import deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import closing
import csv
import gzip
from hashlib import sha256
from http.client import HTTPSConnection, HTTPException
from importlib.metadata import version
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
import sqlite3
import threading
import time
from urllib.parse import quote, urlsplit
from urllib.request import urlopen
from PIL import Image, UnidentifiedImageError
from native_controls import (
    TARGET,
    EXTENDED,
    digest_file,
    independent,
    fingerprint,
    now,
    observe,
    report,
    save,
    setup,
)
from scoring import bounds
from scipy.stats import binomtest

AGENT = "SwarmauriWatermarkBenchmark/1.0 (https://github.com/swarmauri/swarmauri-sdk)"
BASE = "https://storage.googleapis.com/gresearch/wit/wit_v1.train.all-"
MAX_BYTES = 32 * 1024**2
LOCAL = threading.local()
LOCK = threading.Lock()
SCHEDULE = {"request": 0.0, "bytes": 0.0}
HALT = threading.Event()


def pace(key, seconds):
    # Shared by both download threads. Limit aggregate media traffic.
    with LOCK:
        current = time.monotonic()
        start = max(current, SCHEDULE[key])
        SCHEDULE[key] = start + seconds
    if HALT.wait(start - current):
        raise RuntimeError("Stopped")


def metadata(folder, shard):
    path = folder / f"{shard}.tsv.gz"
    if not path.exists():
        tmp = path.with_suffix(".part")
        url = f"{BASE}{shard:05}-of-00010.tsv.gz"
        with urlopen(url, timeout=120) as f, tmp.open("wb") as dst:
            shutil.copyfileobj(f, dst, 1024 * 1024)
            if tmp.stat().st_size != int(f.headers["Content-Length"]):
                raise ValueError("Incomplete WIT metadata")
        tmp.replace(path)
    return path


def candidate(row):
    u = urlsplit(row["image_url"])
    if u.netloc != "upload.wikimedia.org" or u.query or u.fragment:
        return None
    if not re.fullmatch(
        r"/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^/]+\.(?:jpe?g|png)",
        u.path,
        re.I,
    ):
        return None
    w, h = int(row["original_width"]), int(row["original_height"])
    if min(w, h) < 224 or w * h > EXTENDED:
        return None
    path = quote(u.path, safe="/%()_-.")
    return sha256(path.encode()).hexdigest(), path, w, h


def records(folder, db):
    csv.field_size_limit(16 * 1024**2)
    for shard in range(10):
        if db.execute(
            "SELECT 1 FROM shards WHERE id=? AND done=1", (shard,)
        ).fetchone():
            continue
        path = metadata(folder, shard)
        digest = digest_file(path)
        with db:
            db.execute(
                "INSERT OR IGNORE INTO shards VALUES(?,?,0)", (shard, digest)
            )
        if (
            db.execute(
                "SELECT hash FROM shards WHERE id=?", (shard,)
            ).fetchone()[0]
            != digest
        ):
            raise ValueError("Metadata changed")
        with gzip.open(path, "rt", encoding="utf8", newline="") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for line, row in enumerate(reader, 1):
                item = candidate(row)
                if (
                    item
                    and not db.execute(
                        "SELECT 1 FROM attempts WHERE uid=?", (item[0],)
                    ).fetchone()
                ):
                    yield (shard, line, *item)
        # The caller drains outstanding work before marking a shard complete.
        yield (shard,)


def download(path):
    for attempt in range(6):
        pace("request", 0.30)
        if not getattr(LOCAL, "conn", None):
            LOCAL.conn = HTTPSConnection("upload.wikimedia.org", timeout=60)
        conn = LOCAL.conn
        try:
            conn.request("GET", path, headers={"User-Agent": AGENT})
            response = conn.getresponse()
            if response.status in (403, 429) or response.status >= 500:
                retry = response.getheader("Retry-After", "")
                conn.close()
                if response.status == 403:
                    raise RuntimeError("Media access denied")
                delay = max(
                    900 if response.status >= 500 else 120,
                    int(retry) if retry.isdigit() else 0,
                )
                with LOCK:
                    SCHEDULE["request"] = max(
                        SCHEDULE["request"], time.monotonic() + delay
                    )
                print(now(), "backoff", response.status, delay, flush=True)
                continue
            if response.status != 200:
                conn.close()
                return f"http_{response.status}", None
            if response.length is not None and response.length > MAX_BYTES:
                conn.close()
                return "oversize", None
            raw = bytearray()
            while len(raw) <= MAX_BYTES:
                chunk = response.read(65536)
                if not chunk:
                    break
                pace("bytes", len(chunk) / 2_400_000)
                raw.extend(chunk)
            if len(raw) > MAX_BYTES:
                conn.close()
                return "oversize", None
            if response.length:
                conn.close()
                continue
            return "downloaded", raw
        except (HTTPException, OSError):
            conn.close()
            if HALT.wait(min(60, 2**attempt)):
                break
    raise RuntimeError("Repeated network failure. Resume from checkpoint.")


def score(raw, w, h):
    try:
        with Image.open(BytesIO(raw), formats=["JPEG", "PNG"]) as img:
            if img.size != (w, h):
                return "changed_dimensions", None
            img.load()
    except (
        OSError,
        ValueError,
        Image.DecompressionBombError,
        UnidentifiedImageError,
    ):
        return "decode_error", None
    return observe(raw, EXTENDED)


def process(item, pool):
    shard, line, uid, path, w, h = item
    state, raw = download(path)
    if raw is None:
        return uid, state, 0, None, shard, line, None
    digest = sha256(raw).hexdigest()
    size = len(raw)
    task = pool.submit(score, raw, w, h)
    del raw
    return uid, task, size, None, shard, line, digest


def progress(hits, folder, started, count, initial, target):
    n = count - initial
    seconds = time.monotonic() - started
    status = dict(
        utc=now(),
        distinct=count,
        goal=target,
        complete=count >= target,
        elapsed_this_session=seconds,
        added_this_session=n,
        seconds_per_image=seconds / n if n else None,
        rows_remaining=max(0, target - count),
    )
    status["hits"] = hits
    tmp = folder / "progress.tmp"
    tmp.write_text(json.dumps(status, indent=2) + "\n")
    tmp.replace(folder / "progress.json")
    print(now(), count, round(seconds, 2), flush=True)


def run(folder, target, workers):
    identity = dict(
        source="WIT train v1 Commons originals",
        minimum_side=224,
        max_pixels=EXTENDED,
        profiles={
            c.type: {
                k: getattr(c, k)
                for k in (
                    "geometry",
                    "payload_bytes",
                    "parity_bytes",
                    "strength",
                    "legacy_crc16",
                    "adaptive",
                )
            }
            for c in independent.CODECS
        },
        providers=fingerprint(),
        versions={
            k: version(k) for k in ("pillow", "scipy", "numpy", "reedsolo")
        },
    )
    with closing(sqlite3.connect(folder / "run.sqlite")) as db:
        setup(db, identity)
        db.executescript("""
        CREATE TABLE IF NOT EXISTS shards(
            id INTEGER PRIMARY KEY,hash TEXT,done INTEGER);
        CREATE TABLE IF NOT EXISTS audit(
            uid TEXT PRIMARY KEY, shard INTEGER, rownum INTEGER, encoded TEXT);
        """)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=NORMAL")
        initial = count = db.execute(
            "SELECT count(*) FROM samples"
        ).fetchone()[0]
        hits = dict(
            zip(
                (c.type for c in independent.CODECS),
                db.execute(
                    "SELECT count(hybrid),count(neural) FROM samples"
                ).fetchone(),
                strict=True,
            )
        )
        progress(hits, folder, time.monotonic(), count, initial, target)
        started = time.monotonic()
        pending = deque()
        inflight = set()
        print(now(), "starting", count, "goal", target, flush=True)

        def commit():
            nonlocal count
            uid, state, size, values, shard, line, encoded = (
                pending.popleft().result()
            )
            if not isinstance(state, str):
                state, values = state.result()
            inflight.remove(uid)
            with db:
                accepted = save(db, uid, state, size, values)
                db.execute(
                    "INSERT INTO audit VALUES(?,?,?,?)",
                    (uid, shard, line, encoded),
                )
            if accepted:
                count += 1
                for key, value in zip(hits, values[3:], strict=True):
                    hits[key] += int(value is not None)
                if count % 25 == 0:
                    progress(hits, folder, started, count, initial, target)
            return accepted

        with (
            ProcessPoolExecutor(workers) as pool,
            ThreadPoolExecutor(2) as fetchers,
        ):
            try:
                for item in records(folder, db):
                    if len(item) == 1:
                        while pending:
                            commit()
                        with db:
                            db.execute(
                                "UPDATE shards SET done=1 WHERE id=?", item
                            )
                        continue
                    if (folder / "pause").exists() or count >= target:
                        break
                    uid = item[2]
                    if uid in inflight:
                        continue
                    while pending and (
                        len(pending) >= workers + 3
                        or count + len(pending) >= target
                    ):
                        commit()
                    if count >= target:
                        break
                    inflight.add(uid)
                    pending.append(fetchers.submit(process, item, pool))
                while pending:
                    commit()
            finally:
                HALT.set()
                for fut in pending:
                    fut.cancel()
        if identity["providers"] != fingerprint():
            raise ValueError("Providers changed")
        if db.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ValueError("Invalid SQLite checkpoint")
        totals = db.execute(
            "SELECT count(*),count(hybrid),count(neural) FROM samples"
        ).fetchone()
        if totals != (count, *hits.values()):
            raise ValueError("Checkpoint totals changed")
        if count:
            for k in hits.values():
                rate = bounds(k, count)
                interval = binomtest(k, count).proportion_ci(
                    0.95, method="exact"
                )
                if abs(interval.high - rate["upper_ppm"] / 1e6) > 1e-12:
                    raise ValueError("Upper limit mismatch")
        progress(hits, folder, started, count, initial, target)
        report(db, folder, identity)
        if count < target and not (folder / "pause").exists():
            raise RuntimeError("Source exhausted before target")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cache", type=Path)
    parser.add_argument("--target", type=int, default=TARGET)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True, parents=True)
    with (args.cache / "writer.lock").open("a+b") as lock:
        import os

        if os.name == "nt":
            import msvcrt

            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(args.cache, args.target, args.workers)
