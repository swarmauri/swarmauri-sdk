"""Mixed pilot with parallel network and decode, and a single GPU owner."""

import argparse
from collections import deque, Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from queue import Queue, Full, Empty
import sqlite3
from threading import Event
from time import perf_counter
from zipfile import ZipFile

import numpy as np
from PIL import Image
from mixed_pilot import inputs, manifest
import native_controls as native


def decode(item):
    try:
        return decode_image(item)
    except (OSError, Image.DecompressionBombError):
        name, raw, _ = item
        return (name, "invalid", len(raw), None), None


def decode_image(item):
    name, raw, error = item
    if error:
        return (name, error, 0, None), None
    with Image.open(BytesIO(raw)) as img:
        w, h = img.size
        if min(w, h) < 224 or w * h > native.EXTENDED:
            return (
                name,
                "small" if min(w, h) < 224 else "large",
                len(raw),
                None,
            ), None
        pixels = np.asarray(img.convert("RGB"))
    digest = sha256(f"RGB:{w}:{h}:".encode())
    digest.update(pixels)
    return (name, "ok", len(raw), (digest.hexdigest(), w, h)), pixels


def replay(pixels):
    img = Image.fromarray(pixels)
    hits = []
    for reader in native.independent.CODECS:
        payload = reader.extract(img)
        if payload is not None and reader.extract(img) != payload:
            raise ValueError("Unstable detection")
        hits.append(None if payload is None else payload.hex())
    return hits


def batches(items, workers, size):
    # Download and decode ahead while the owner schedules the current batch.
    ready = Queue(maxsize=workers * 2 + size * 2)
    cancel = Event()

    def feed():
        with ThreadPoolExecutor(workers) as pool:
            for item in items:
                task = pool.submit(decode, item)
                while not cancel.is_set():
                    try:
                        ready.put(task, timeout=0.25)
                        break
                    except Full:
                        pass
                if cancel.is_set():
                    return

    with ThreadPoolExecutor(1) as loader:
        future = loader.submit(feed)
        try:
            batch = []
            while True:
                if future.done() and ready.empty():
                    future.result()
                    if batch:
                        yield batch
                    return
                try:
                    task = ready.get(timeout=0.1)
                except Empty:
                    continue
                batch.append(task.result())
                if len(batch) == size:
                    yield batch
                    batch = []
        finally:
            cancel.set()


def evaluate(items, workers, size, engine, timings=None):
    if timings is None:
        timings = Counter()
    pending = deque()

    def finish():
        row, job = pending.popleft()
        if row[1] != "ok":
            return row
        t = perf_counter()
        hits = (None, None) if job is None else job.result()
        timings["replay_wait"] += perf_counter() - t
        return (*row[:3], (*row[3], *hits))

    with ThreadPoolExecutor(workers) as cpu:
        stream = iter(batches(items, workers, size))
        while True:
            t = perf_counter()
            batch = next(stream, None)
            timings["input_wait"] += perf_counter() - t
            if batch is None:
                break
            pixels = [image for _, image in batch if image is not None]
            t = perf_counter()
            flags = iter(
                engine.classify(pixels) if engine else [True] * len(pixels)
            )
            timings["screen"] += perf_counter() - t
            for row, image in batch:
                job = None
                if image is not None and next(flags):
                    job = cpu.submit(replay, image)
                    if engine:
                        engine.replays += 1
                pending.append((row, job))
            while pending and (
                len(pending) > 2 * size
                or pending[0][1] is None
                or pending[0][1].done()
            ):
                yield finish()
        while pending:
            yield finish()


def run(args):
    folder = args.folder
    folder.mkdir(parents=True, exist_ok=True)
    index = folder / "manifest.txt"
    if args.manifest:
        if index.exists() and index.read_bytes() != args.manifest.read_bytes():
            raise ValueError("Manifest mismatch")
        if not index.exists():
            index.write_bytes(args.manifest.read_bytes())
    manifest(index, args.count)
    records = index.read_text().splitlines()
    if len(records) < args.count:
        raise ValueError("Manifest too short")
    engine = None
    if args.engine == "cuda":
        from device_batch import DeviceBatch

        engine = DeviceBatch(native.independent.CODECS)
        with ZipFile(args.warmup) as z:
            data = []
            for name in sorted(z.namelist()):
                if name.endswith(".jpg"):
                    pixels = decode((name, z.read(name), None))[1]
                    if pixels is not None:
                        data.append(pixels)
                if len(data) == args.batch:
                    break
            engine.classify(data)
    with closing(sqlite3.connect(folder / "pilot.sqlite")) as db:
        files = (
            "batch_pilot.py",
            "device_batch.py",
            "screen.cu",
            "deblur.cu",
            "perspective.cu",
            "mixed_pilot.py",
            "paired.py",
            "stream_coco.py",
            "native_controls.py",
        )
        native.setup(
            db,
            dict(
                engine=args.engine,
                workers=args.workers,
                connections=args.connections,
                batch=args.batch,
                count=args.count,
                manifest=native.digest_file(index),
                providers=native.fingerprint(),
                scoring={
                    n: native.digest_file(Path(__file__).with_name(n))
                    for n in files
                },
            ),
        )
        db.execute(
            "CREATE TABLE windows(attempted INTEGER,accepted INTEGER,"
            "elapsed REAL,rate REAL)"
        )
        db.execute("CREATE TABLE audit(replays INTEGER)")
        db.execute("CREATE TABLE stages(stage TEXT PRIMARY KEY, seconds REAL)")
        timings = Counter()
        accepted = 0
        start = perf_counter()
        for i, row in enumerate(
            evaluate(
                inputs(records, args.count, args.connections),
                args.workers,
                args.batch,
                engine,
                timings,
            ),
            1,
        ):
            accepted += native.save(db, *row)
            if row[3] and any(x is not None for x in row[3][3:]):
                print("DETECTION", row, flush=True)
            if i % 100 == 0 or i == args.count:
                db.commit()
                elapsed = perf_counter() - start
                db.execute(
                    "INSERT INTO windows VALUES (?,?,?,?)",
                    (i, accepted, elapsed, accepted / elapsed),
                )
                db.commit()
                print(
                    i,
                    accepted,
                    round(elapsed, 2),
                    round(accepted / elapsed, 2),
                    engine.replays if engine else accepted,
                    flush=True,
                )
        db.executemany("INSERT INTO stages VALUES(?,?)", timings.items())
        print(timings, flush=True)
        db.execute(
            "INSERT INTO audit VALUES(?)",
            (engine.replays if engine else accepted,),
        )
        db.commit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--warmup", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--engine", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--connections", type=int, default=16)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--count", type=int, default=1200)
    args = parser.parse_args()
    if args.engine == "cuda" and not args.warmup:
        parser.error("Provide a local validation ZIP with --warmup for CUDA")
    if min(args.count, args.batch, args.workers, args.connections) < 1:
        parser.error("Use positive counts")
    run(args)
