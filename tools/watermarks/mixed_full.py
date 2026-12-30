"""Resumable native-size paired CUDA controls. Run from the frozen copy."""

from collections import deque
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from importlib.metadata import version
from pathlib import Path
import argparse
import json
import os
import sqlite3
import time
from urllib.request import Request, urlopen

import native_controls as native
from batch_pilot import evaluate
from device_batch import DeviceBatch
from mixed_index import ETAG, GOAL
from mixed_pilot import fetch
from stream_coco import CHUNK, entries

COCO = {
    "train": '"62ff7d7fbcc7e0c0604cbb0f9047ce77-2306"',
    "unlabeled": '"9a34e756dff70baa95970d77d1f9ccb7-2400"',
}
# The first 3,101 archive members have already been used in pilots.
START = {"train": 253978422, "unlabeled": 255253644}
CAP = 225000


def archive_chunk(split, start):
    end = start + CHUNK - 1
    url = f"https://s3.us-east-1.amazonaws.com/images.cocodataset.org/zips/{split}2017.zip"
    req = Request(
        url, headers={"Range": f"bytes={start}-{end}", "If-Match": COCO[split]}
    )
    for attempt in range(6):
        try:
            with urlopen(req, timeout=60) as r:
                if (
                    r.status != 206
                    or r.headers["ETag"] != COCO[split]
                    or not r.headers["Content-Range"].startswith(
                        f"bytes {start}-{end}/"
                    )
                ):
                    raise ValueError("COCO snapshot mismatch")
                data = r.read(CHUNK)
                if len(data) != CHUNK:
                    raise OSError("Partial COCO range")
                return data
        except OSError:
            if attempt == 5:
                raise
            time.sleep(2**attempt)


def chunks(pool, split, start):
    pending = deque(
        pool.submit(archive_chunk, split, start + i * CHUNK) for i in range(2)
    )
    pos = start + 2 * CHUNK
    while True:
        yield pending.popleft().result()
        pending.append(pool.submit(archive_chunk, split, pos))
        pos += CHUNK


def records(folder, seq):
    with closing(
        sqlite3.connect(
            folder / "index.sqlite", timeout=60, check_same_thread=False
        )
    ) as db:
        while not (folder / "pause").exists():
            rows = db.execute(
                "SELECT * FROM images WHERE seq>? ORDER BY seq LIMIT 1024",
                (seq,),
            ).fetchall()
            if not rows:
                if (
                    db.execute("SELECT total FROM progress").fetchone()[0]
                    >= GOAL
                ):
                    raise RuntimeError("Metadata queue exhausted")
                time.sleep(2)
            for row in rows:
                seq = row[0]
                yield seq, " ".join(map(str, row[1:]))


def get_photo(entry):
    uid, raw, error = fetch(entry)
    return uid, raw, error


def sources(folder, state):
    offsets = state["offsets"].copy()
    attempts = state["attempts"]
    coco = state["coco"]
    failures = 0
    rows = records(folder, state["inat"])
    with (
        ThreadPoolExecutor(20) as downloads,
        ThreadPoolExecutor(4) as archives,
    ):
        pending = deque()
        streams = {
            s: entries(chunks(archives, s, offsets[s]), offsets[s])
            for s in COCO
        }
        while not (folder / "pause").exists():
            while len(pending) < 60:
                entry = next(rows, None)
                if entry is None:
                    return
                seq, line = entry
                pending.append((seq, downloads.submit(get_photo, line)))
            if attempts % 17 == 0 and coco < CAP:
                source = ("unlabeled", "train")[coco % 2]
                name, raw, pos = next(streams[source])
                error = None
                coco += 1
            else:
                source = "inat"
                pos, job = pending.popleft()
                name, raw, error = job.result()
                failures = (
                    failures + 1
                    if error and error != "changed_dimensions"
                    else 0
                )
                if failures >= 8:
                    raise ConnectionError("Repeated source failures")
            attempts += 1
            yield (name, source, pos), raw, error


def identity(folder):
    root = Path(__file__).parent
    return dict(
        target=native.TARGET,
        engine="cuda",
        batch=10,
        connections=20,
        metadata=ETAG,
        coco=COCO,
        initial_offsets=START,
        excluded=native.digest_file(folder / "exclude.txt"),
        providers=native.fingerprint(),
        files={
            f.name: native.digest_file(f)
            for f in root.iterdir()
            if f.suffix in (".py", ".cu")
        },
        versions={
            p: version(p)
            for p in ("numpy", "scipy", "pillow", "cupy-cuda12x", "reedsolo")
        },
    )


def restore(db, config):
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=FULL")
    native.setup(db, config)
    db.execute(
        "CREATE TABLE IF NOT EXISTS checkpoint("
        "id INTEGER PRIMARY KEY, data TEXT)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS history("
        "attempts INTEGER PRIMARY KEY, accepted INTEGER,utc TEXT,"
        "seconds REAL,hybrid INTEGER,neural INTEGER)"
    )
    row = db.execute("SELECT data FROM checkpoint").fetchone()
    state = (
        json.loads(row[0])
        if row
        else dict(
            attempts=0,
            accepted=0,
            offsets=START.copy(),
            inat=0,
            coco=0,
            seconds=0.0,
            hybrid=0,
            neural=0,
            counts={},
        )
    )
    totals = db.execute(
        "SELECT count(*),count(hybrid),count(neural) FROM samples"
    ).fetchone()
    if (
        totals != (state["accepted"], state["hybrid"], state["neural"])
        or db.execute("SELECT count(*) FROM attempts").fetchone()[0]
        != state["attempts"]
        or state["inat"] + state["coco"] != state["attempts"]
    ):
        raise ValueError("Checkpoint disagrees with scores")
    return state


def record(db, state, result):
    (uid, source, pos), status, size, values = result
    if source == "inat":
        if pos != state["inat"] + 1:
            raise ValueError("Observation gap")
        state["inat"] = pos
    else:
        if pos <= state["offsets"][source]:
            raise ValueError("Archive cursor reversed")
        state["offsets"][source] = pos
        state["coco"] += 1
    state["attempts"] += 1
    hit = False
    if native.save(db, uid, status, size, values):
        state["accepted"] += 1
        counts = state["counts"]
        counts[source] = counts.get(source, 0) + 1
        for name, payload in zip(
            ("hybrid", "neural"), values[3:], strict=True
        ):
            if payload is not None:
                state[name] += 1
                hit = True
                print("DETECTION", name, uid, values, flush=True)
    return hit


def checkpoint(db, folder, state):
    state["utc"] = native.now()
    state["rate"] = state["accepted"] / max(0.001, state["seconds"])
    data = json.dumps(state, sort_keys=True)
    db.execute("INSERT OR REPLACE INTO checkpoint VALUES(1,?)", (data,))
    db.execute(
        "INSERT OR REPLACE INTO history VALUES(?,?,?,?,?,?)",
        tuple(
            state[k]
            for k in (
                "attempts",
                "accepted",
                "utc",
                "seconds",
                "hybrid",
                "neural",
            )
        ),
    )
    db.commit()
    tmp = folder / "progress.tmp"
    tmp.write_text(data + "\n")
    tmp.replace(folder / "progress.json")
    print(data, flush=True)


def run(folder, stop_after=None):
    config = identity(folder)
    with closing(sqlite3.connect(folder / "run.sqlite", timeout=60)) as db:
        state = restore(db, config)
        initial = state["attempts"]
        if (
            state["accepted"] < native.TARGET
            and not (folder / "pause").exists()
        ):
            engine = DeviceBatch(native.independent.CODECS)
            print(
                "CUDA",
                engine.cp.cuda.runtime.getDeviceProperties(0)["name"],
                "resuming",
                state,
                flush=True,
            )
            begin = time.perf_counter()
            seconds = state["seconds"]
            stream = sources(
                folder, dict(state, offsets=state["offsets"].copy())
            )
            with closing(evaluate(stream, 6, 10, engine)) as results:
                for result in results:
                    hit = record(db, state, result)
                    stop = (
                        state["accepted"] == native.TARGET
                        or (folder / "pause").exists()
                        or (
                            stop_after
                            and state["attempts"] - initial >= stop_after
                        )
                    )
                    if hit or stop or state["attempts"] % 100 == 0:
                        state["seconds"] = (
                            seconds + time.perf_counter() - begin
                        )
                        checkpoint(db, folder, state)
                    if stop:
                        break
                else:
                    state["seconds"] = seconds + time.perf_counter() - begin
                    checkpoint(db, folder, state)
        if state["accepted"] == native.TARGET:
            if config != identity(folder) or db.execute(
                "PRAGMA integrity_check"
            ).fetchone() != ("ok",):
                raise ValueError("Final integrity mismatch")
            restore(db, config)
            native.report(db, folder, config)
            print("COMPLETE", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--stop-after", type=int)
    args = parser.parse_args()
    with (args.folder / "writer.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt

            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for retry in range(12):
            try:
                run(args.folder, args.stop_after)
                break
            except (ConnectionError, TimeoutError) as exc:
                print("Transient error", exc, flush=True)
                if retry == 11 or (args.folder / "pause").exists():
                    raise
                time.sleep(min(300, 10 * 2**retry))
