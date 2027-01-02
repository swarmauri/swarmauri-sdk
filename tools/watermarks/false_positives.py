"""Run fresh unmarked controls without modifying the original evidence."""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import version
from io import BytesIO
import json
from pathlib import Path
import platform
import shutil
from zipfile import ZipFile

from PIL import Image, ImageOps
import independent
from independent import fingerprint as fingerprint

DATA = independent.ROOT
OUT = Path(__file__).parent / "evidence"
NAMES = [c.type for c in independent.CODECS]


def now():
    return datetime.now(timezone.utc).isoformat()


def photo(source, name):
    with Image.open(BytesIO(source.read(name))) as im:
        return ImageOps.fit(
            im.convert("RGB"), (320, 320), method=Image.Resampling.LANCZOS
        )


def photos(folder, index):
    rows = []
    with ZipFile(DATA / "val2017.zip") as z:
        names = sorted(n for n in z.namelist() if n.endswith(".jpg"))
        if len(names) != 5000:
            raise ValueError("Incomplete COCO source")
        for name in names[index * 50 : index * 50 + 50]:
            im = photo(z, name)
            found = independent.detect(im)
            rows.append(
                dict(
                    file=name,
                    sha=sha256(im.tobytes()).hexdigest(),
                    outputs={
                        c: None if hit is None else hit.hex()
                        for c, hit in zip(NAMES, found, strict=True)
                    },
                )
            )
    path = folder / f"coco-{index:03}.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows))
    tmp.replace(path)


def job(folder, kind, index):
    independent.ROOT = folder
    if kind == "coco":
        photos(folder, index)
    elif kind == "draw":
        independent.drawing_trial(index)
    else:
        independent.cifar_trial(index)
    return kind, index


def run(folder, workers):
    folder.mkdir(parents=True, exist_ok=False)
    identity = dict(
        started=now(),
        workers=workers,
        python=platform.python_version(),
        sources=fingerprint(),
        versions={
            n: version(n)
            for n in (
                "pillow",
                "numpy",
                "scipy",
                "scikit-image",
                "reedsolo",
                "swarmauri_watermark_hybrid",
                "swarmauri_watermark_neural",
                "swarmauri_base",
            )
        },
        profiles={
            c.type: {
                k: getattr(c, k)
                for k in (
                    "payload_bytes",
                    "parity_bytes",
                    "strength",
                    "adaptive",
                    "geometry",
                    "legacy_crc16",
                )
            }
            for c in independent.CODECS
        },
    )
    (folder / "run.json").write_text(json.dumps(identity, indent=2))
    for name in [
        "categories.txt",
        "cifar.bin",
        *(f"{i:03}.bin" for i in range(345)),
    ]:
        shutil.copyfile(DATA / name, folder / name)
    counts = {"cifar": 60, "coco": 100, "draw": 345}
    completed = dict.fromkeys(counts, 0)
    print("Beginning", identity["started"], flush=True)
    with ProcessPoolExecutor(workers) as pool:
        jobs = [
            pool.submit(job, folder, k, i)
            for k, n in counts.items()
            for i in range(n)
        ]
        for f in as_completed(jobs):
            k, i = f.result()
            completed[k] += 1
            if completed[k] % 10 == 0 or completed[k] == counts[k]:
                print(now(), completed, flush=True)
    if fingerprint() != identity["sources"]:
        raise ValueError("Provider changed during run")
    identity["finished"] = now()
    (folder / "complete.json").write_text(json.dumps(identity, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=16)
    args = parser.parse_args()
    run(args.folder.resolve(), args.workers)
