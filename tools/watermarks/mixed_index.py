"""Build a resumable queue of distinct iNaturalist observations."""

from collections import Counter
from contextlib import closing
import gzip
from itertools import islice
from pathlib import Path
import random
import sqlite3
import sys
import time
from urllib.request import Request, urlopen

ETAG = '"00e903a1c2c02a793242ec4ede920d18-42"'
URL = "https://inaturalist-open-data.s3.amazonaws.com/photos.csv.gz"
CHUNK = 16 * 1024**2
GOAL = 4_250_000


class Ranges:
    def __init__(self, folder):
        self.folder = folder
        self.start = 0
        self.buf = b""
        self.i = 0

    def read(self, n):
        if self.i == len(self.buf):
            name = self.folder / f"metadata-{self.start}.gzpart"
            if not name.exists():
                end = self.start + CHUNK - 1
                req = Request(
                    URL,
                    headers={
                        "Range": f"bytes={self.start}-{end}",
                        "If-Match": ETAG,
                    },
                )
                for retry in range(8):
                    try:
                        with urlopen(req, timeout=90) as r:
                            if (
                                r.status != 206
                                or r.headers["ETag"] != ETAG
                                or not r.headers["Content-Range"].startswith(
                                    f"bytes {self.start}-{end}/"
                                )
                            ):
                                raise ValueError(
                                    "Unexpected metadata version or range"
                                )
                            data = r.read(CHUNK)
                            if len(data) != CHUNK:
                                raise OSError("Short metadata range")
                        break
                    except OSError:
                        if retry == 7:
                            raise
                        time.sleep(min(60, 2**retry))
                tmp = name.with_suffix(".tmp")
                tmp.write_bytes(data)
                tmp.replace(name)
            self.buf = name.read_bytes()
            self.start += len(self.buf)
            self.i = 0
        block = self.buf[self.i : self.i + n]
        self.i += len(block)
        return block


def candidates(lines, excluded):
    for line in lines:
        fields = line.rstrip(b"\r\n").split(b"\t")
        if len(fields) != 9:
            continue
        _, photo, obs, observer, ext, lic, w, h, pos = fields
        if (
            pos != b"0"
            or ext != b"jpg"
            or lic not in (b"CC0", b"CC-BY")
            or not all(s.isdigit() for s in (photo, observer, w, h))
            or not obs
            or obs in excluded
        ):
            continue
        w, h = int(w), int(h)
        if min(w, h) >= 224 and w * h <= 2048**2:
            yield int(photo), obs.decode(), int(observer), w, h


def build(folder):
    excluded = {
        r.split()[1]
        for r in (folder / "exclude.txt").read_bytes().splitlines()
    }
    with closing(sqlite3.connect(folder / "index.sqlite", timeout=90)) as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript("""
        CREATE TABLE IF NOT EXISTS images(
            seq INTEGER PRIMARY KEY,photo INTEGER UNIQUE,obs TEXT UNIQUE,
            observer INTEGER,w INTEGER,h INTEGER);
        CREATE TABLE IF NOT EXISTS progress(
            id INTEGER PRIMARY KEY,blocks INTEGER,total INTEGER);
        INSERT OR IGNORE INTO progress VALUES(1,0,0);
        """)
        blocks, total = db.execute(
            "SELECT blocks,total FROM progress"
        ).fetchone()
        if total >= GOAL:
            return
        usage = Counter(
            dict(
                db.execute(
                    "SELECT observer,count(*) FROM images GROUP BY observer"
                )
            )
        )
        with gzip.GzipFile(fileobj=Ranges(folder)) as f:
            next(f)
            rows = candidates(f, excluded)
            for k in range(100000):
                if (folder / "pause").exists():
                    return
                batch = list(islice(rows, 25000))
                if not batch:
                    raise ValueError("Metadata exhausted")
                if k < blocks:
                    continue
                random.Random(703 + k).shuffle(batch)
                with db:
                    for row in batch:
                        observer = row[2]
                        if usage[observer] >= 1000:
                            continue
                        cur = db.execute(
                            "INSERT OR IGNORE INTO images "
                            "VALUES(NULL,?,?,?,?,?)",
                            row,
                        )
                        if cur.rowcount:
                            usage[observer] += 1
                            total += 1
                    db.execute(
                        "UPDATE progress SET blocks=?,total=?", (k + 1, total)
                    )
                print(k + 1, total, len(usage), flush=True)
                if total >= GOAL:
                    break


if __name__ == "__main__":
    build(Path(sys.argv[1]))
