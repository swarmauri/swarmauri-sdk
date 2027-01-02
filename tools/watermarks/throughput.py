"""Measure warm paired scoring with ZIP reads, RGB digests and SQLite."""

import argparse
import multiprocessing
from pathlib import Path
from collections import deque
from stream_coco import stream
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from time import perf_counter
from zipfile import ZipFile
import sqlite3
import native_controls as native


@lru_cache(maxsize=1)
def archive(path):
    return ZipFile(path)


def score(job):
    path, name, engine = job
    raw = path if isinstance(path, bytes) else archive(path).read(name)
    state, values = native.observe(raw, native.EXTENDED, engine)
    return name, state, len(raw), values


def warmup(job, barrier):
    score(job)
    barrier.wait(timeout=180)


def bounded(pool, jobs, limit):
    pending = deque()

    def result():
        task, cursor = pending.popleft()
        return task.result(), cursor

    for job, cursor in jobs:
        pending.append((pool.submit(score, job), cursor))
        if len(pending) >= limit:
            yield result()
    while pending:
        yield result()


def run(args):
    with ZipFile(args.path) as z:
        names = sorted(n for n in z.namelist() if n.endswith(".jpg"))
    barrier = multiprocessing.Barrier(args.workers)
    with (
        ProcessPoolExecutor(
            args.workers,
            initializer=warmup,
            initargs=((args.path, names[0], args.engine), barrier),
        ) as pool,
        sqlite3.connect(args.db) as db,
    ):
        native.setup(
            db,
            dict(
                engine=args.engine,
                stream=args.stream,
                providers=native.fingerprint(),
                input_id="coco2017-train-unlabeled"
                if args.stream
                else native.digest_file(Path(args.path)),
                scoring={
                    name: native.digest_file(Path(__file__).with_name(name))
                    for name in (
                        "paired.py",
                        "deblur.cu",
                        "perspective.cu",
                        "stream_coco.py",
                        "native_controls.py",
                        "throughput.py",
                    )
                },
            ),
        )
        db.execute(
            "CREATE TABLE IF NOT EXISTS offsets("
            "split TEXT PRIMARY KEY, pos INTEGER)"
        )
        done = db.execute("SELECT count(*) FROM attempts").fetchone()[0]
        offsets = dict(db.execute("SELECT split,pos FROM offsets"))
        if args.count <= done:
            print("Already processed", done)
            return

        def jobs(names):
            return ((args.path, n, args.engine) for n in names)

        list(pool.map(score, jobs([names[0]] * args.workers)))
        start = perf_counter()
        count = 0
        inputs = (
            (
                ((raw, name, args.engine), cursor)
                for name, raw, cursor in stream(args.count, done, offsets)
            )
            if args.stream
            else ((job, None) for job in jobs(names[done : args.count]))
        )
        for i, (row, cursor) in enumerate(
            bounded(pool, inputs, args.workers * 12), 1
        ):
            count += native.save(db, *row)
            if cursor:
                db.execute(
                    "INSERT OR REPLACE INTO offsets VALUES(?,?)", cursor
                )
            if i % 100 == 0:
                db.commit()
                print(
                    i,
                    count,
                    round(count / (perf_counter() - start), 2),
                    flush=True,
                )
        db.commit()
        print(
            args.engine,
            args.workers,
            count,
            count / (perf_counter() - start),
            flush=True,
        )
        print(
            db.execute(
                "SELECT count(*),avg(w*h),count(hybrid),count(neural) "
                "FROM samples"
            ).fetchone()
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--stream", action="store_true")
    parser.add_argument("--db", default=":memory:")
    parser.add_argument(
        "--engine", choices=("reference", "paired", "cuda"), default="cuda"
    )
    parser.add_argument("--workers", type=int, default=15)
    parser.add_argument("--count", type=int, default=500)
    run(parser.parse_args())
