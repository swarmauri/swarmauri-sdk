"""Bounded, interleaved COCO Train and Unlabeled ZIP prefix streams."""

from concurrent.futures import ThreadPoolExecutor
from collections import deque
import struct
from urllib.request import Request, urlopen
import zlib

CHUNK = 8 * 1024**2
HEADER = struct.Struct("<4s5H3I2H")


def fetch(url, start):
    end = start + CHUNK - 1
    req = Request(url, headers={"Range": f"bytes={start}-{end}"})
    with urlopen(req, timeout=45) as response:
        if response.status != 206 or not response.headers[
            "Content-Range"
        ].startswith(f"bytes {start}-{end}/"):
            raise IOError("Range unavailable")
        data = response.read(CHUNK)
        if len(data) != CHUNK:
            raise IOError("Short range")
        return data


def chunks(pool, split, offset):
    url = f"https://s3.us-east-1.amazonaws.com/images.cocodataset.org/zips/{split}2017.zip"
    pending = deque(
        pool.submit(fetch, url, offset + i * CHUNK) for i in range(3)
    )
    start = offset + 3 * CHUNK
    while True:
        yield pending.popleft().result()
        pending.append(pool.submit(fetch, url, start))
        start += CHUNK


def entries(parts, offset=0):
    buf = bytearray()

    def take(n):
        nonlocal offset
        while len(buf) < n:
            buf.extend(next(parts))
        result = bytes(buf[:n])
        del buf[:n]
        offset += n
        return result

    while True:
        magic, _, flags, method, _, _, crc, n, size, a, b = HEADER.unpack(
            take(HEADER.size)
        )
        if (
            magic != b"PK\x03\x04"
            or flags & 9
            or method not in (0, 8)
            or max(n, size) > 32 * 1024**2
        ):
            raise ValueError("Unsupported COCO ZIP member")
        name = take(a).decode()
        take(b)
        data = take(n)
        if method == 8:
            decoder = zlib.decompressobj(-15)
            data = decoder.decompress(data, size + 1)
            if not decoder.eof:
                raise ValueError("Invalid deflate stream")
        if len(data) != size or zlib.crc32(data) != crc:
            raise ValueError("ZIP integrity failure")
        if name.endswith(".jpg"):
            yield name, data, offset


def stream(count, done, offsets):
    with ThreadPoolExecutor(6) as pool:
        splits = ("train", "unlabeled")
        sources = [
            entries(chunks(pool, s, offsets.get(s, 0)), offsets.get(s, 0))
            for s in splits
        ]
        for i in range(done, count):
            name, raw, offset = next(sources[i % 2])
            yield name, raw, (splits[i % 2], offset)
