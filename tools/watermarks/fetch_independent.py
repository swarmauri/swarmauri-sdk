"""Fetch benchmark inputs under WM_DATA. Do not redistribute source images."""

import hashlib
from pathlib import Path
import os
import time
import concurrent.futures as futures
import urllib.request as web
import urllib.parse as parse

import numpy as np

ROOT = Path(os.environ["WM_DATA"])
ROOT.mkdir(parents=True, exist_ok=True)
CATEGORIES = "https://raw.githubusercontent.com/googlecreativelab/quickdraw-dataset/master/categories.txt"


def download(filename, url, md5):
    dest = ROOT / filename
    if not dest.exists():
        web.urlretrieve(url, dest.with_suffix(".part"))
        dest.with_suffix(".part").replace(dest)
    with dest.open("rb") as f:
        if hashlib.file_digest(f, "md5").hexdigest() != md5:
            raise ValueError(f"Unexpected archive checksum for {filename}")


def drawing(pair):
    i, name = pair
    dest = ROOT / f"{i:03}.bin"
    if dest.exists() and dest.stat().st_size == 11300 * 784:
        return
    url = "https://storage.googleapis.com/quickdraw_dataset/full/numpy_bitmap/"
    request = web.Request(
        url + parse.quote(name), headers={"Range": "bytes=0-8959999"}
    )
    for retry in range(4):
        try:
            with web.urlopen(request, timeout=60) as r:
                if np.lib.format.read_magic(r) != (1, 0):
                    raise ValueError("Unsupported NPY format")
                (n, m), fortran, dt = np.lib.format.read_array_header_1_0(r)
                if m != 784 or fortran or dt != np.uint8 or n < 11300:
                    raise ValueError(f"Unexpected dataset shape for {name}")
                data = r.read(11300 * 784)
                if len(data) != 11300 * 784:
                    raise OSError("Incomplete download")
                dest.write_bytes(data)
                return
        except OSError:
            if retry == 3:
                raise
            time.sleep(2**retry)


if __name__ == "__main__":
    categories = ROOT / "categories.txt"
    if not categories.exists():
        web.urlretrieve(CATEGORIES, categories)
    expected = (
        "6326fde883ce71b53153bdf50b3671dc6652c8c14e67c7d07d23c1af6d103f4b"
    )
    if hashlib.sha256(categories.read_bytes()).hexdigest() != expected:
        raise ValueError("Quick Draw categories have changed")
    download(
        "cifar.tar.gz",
        "https://www.cs.toronto.edu/~kriz/cifar-10-binary.tar.gz",
        "c32a1d4ab5d03f1284b67883e8d87530",
    )
    download(
        "val2017.zip",
        "https://s3.amazonaws.com/images.cocodataset.org/zips/val2017.zip",
        "442b8da7639aecaf257c1dceb8ba8c80",
    )
    with futures.ThreadPoolExecutor(6) as pool:
        list(pool.map(drawing, enumerate(categories.read_text().splitlines())))
