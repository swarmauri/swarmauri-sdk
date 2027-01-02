"""Paired frozen-codec trials on independent public images."""

import os
import hashlib
import json
import time
import tarfile
from io import BytesIO
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark

import swarmauri_base.watermarks as shared
import swarmauri_watermark_hybrid as hybrid
import swarmauri_watermark_neural as neural

from zipfile import ZipFile
from PIL import ImageOps
from scoring import quality


ROOT = Path(os.environ["WM_DATA"])
CODECS = (HybridWatermark(), NeuralWatermark())


def fingerprint(*, visible=False):
    """Namespace file hashes so provider modules cannot overwrite each other."""
    if visible:
        import swarmauri_watermark_visible as overlay
        modules = (overlay,)
    else:
        modules = (shared, hybrid, neural)
    return {
        f"{module.__name__}/{path.name}": hashlib.sha256(path.read_bytes()).hexdigest()
        for module in modules
        for path in sorted(Path(module.__file__).parent.glob("*.py"))
    }


def detect(image):
    return [c.extract(image) for c in CODECS]


def drawing_trial(index):
    src = ROOT / f"{index:03}.bin"
    dest = ROOT / f"draw-{index:03}.json"
    if dest.exists():
        return index
    data = np.fromfile(src, np.uint8).reshape(11300, 28, 28)
    ids = bytearray()
    hits = []
    start = time.perf_counter()
    for i, row in enumerate(data):
        image = Image.fromarray(row).resize(
            (128, 128), Image.Resampling.BILINEAR
        )
        uid = hashlib.sha256(image.tobytes()).digest()
        ids.extend(uid)
        for provider, hit in zip(CODECS, detect(image)):
            if hit is not None:
                hits.append([i, uid.hex(), provider.type, hit.hex()])
    (ROOT / f"draw-{index:03}.ids").write_bytes(ids)
    record = dict(
        index=index,
        source_sha256=hashlib.sha256(data.tobytes()).hexdigest(),
        hits=hits,
        seconds=time.perf_counter() - start,
    )
    dest.with_suffix(".tmp").write_text(json.dumps(record))
    dest.with_suffix(".tmp").replace(dest)
    return index


def drawings(workers):
    with ProcessPoolExecutor(workers) as pool:
        for i in pool.map(
            drawing_trial,
            range(len((ROOT / "categories.txt").read_text().splitlines())),
        ):
            if i % 10 == 0:
                print(i, flush=True)


def jpeg(image, q):
    buf = BytesIO()
    image.save(buf, "JPEG", quality=q)
    with Image.open(buf) as copy:
        return copy.convert("RGB")


def transforms(im):
    def resize(img, size):
        return img.resize(size, Image.Resampling.LANCZOS)

    crop = im.crop((27, 0, 267, 320))
    half = resize(im, (160, 160))
    turn = im.transpose(Image.Transpose.ROTATE_90)
    yield "original", im
    yield "jpeg70", jpeg(im, 70)
    yield "half", half
    yield "crop75", crop
    yield "half_jpeg85", jpeg(half, 85)
    yield "crop75_jpeg70", jpeg(crop, 70)
    yield "rotate90_jpeg85", jpeg(turn, 85)
    yield "rotate90_half_jpeg85", jpeg(resize(turn, (160, 160)), 85)
    yield "crop75_resize75_jpeg85", jpeg(resize(crop, (180, 240)), 85)
    yield "rotate5_jpeg85", jpeg(im.rotate(5, Image.Resampling.BICUBIC), 85)


def photo_row(name, src):
    payload = hashlib.sha256(name.encode()).digest()[:6]
    row = {
        "file": name,
        "id": payload.hex(),
        "sha": hashlib.sha256(src.tobytes()).hexdigest(),
    }
    for codec in CODECS:
        result = {"negative": codec.detect(src)}
        marked = codec.embed(src, payload)
        result.update(quality(src, marked))
        for key, variant in transforms(marked):
            found = codec.extract(variant)
            result[key] = None if found is None else found.hex()
        row[codec.type] = result
    return row


def photo_trial(index):
    dest = ROOT / f"photo-{index:03}.json"
    if dest.exists():
        return index
    rows = []
    with ZipFile(ROOT / "val2017.zip") as z:
        names = sorted(n for n in z.namelist() if n.endswith(".jpg"))
        assert len(names) == 5000
        for name in names[index * 25 : (index + 1) * 25]:
            with Image.open(BytesIO(z.read(name))) as img:
                src = ImageOps.fit(
                    img.convert("RGB"),
                    (320, 320),
                    method=Image.Resampling.LANCZOS,
                )
            rows.append(photo_row(name, src))
    dest.with_suffix(".tmp").write_text(json.dumps(rows))
    dest.with_suffix(".tmp").replace(dest)
    return index


def cifar_trial(index):
    data = np.memmap(
        ROOT / "cifar.bin", mode="r", dtype=np.uint8, shape=(60000, 3073)
    )
    ids = bytearray()
    hits = []
    dest = ROOT / f"cifar-{index:03}.json"
    if dest.exists():
        return index
    for i in range(index * 1000, (index + 1) * 1000):
        img = Image.fromarray(
            data[i, 1:].reshape(3, 32, 32).transpose(1, 2, 0)
        ).resize((128, 128), Image.Resampling.LANCZOS)
        uid = hashlib.sha256(img.tobytes()).digest()
        ids.extend(uid)
        for c, h in zip(CODECS, detect(img)):
            if h is not None:
                hits.append([i, uid.hex(), c.type, h.hex()])
    dest.with_suffix(".ids").write_bytes(ids)
    dest.with_suffix(".tmp").write_text(json.dumps({"hits": hits}))
    dest.with_suffix(".tmp").replace(dest)
    return index


def photos(workers):
    with (
        tarfile.open(ROOT / "cifar.tar.gz") as archive,
        (ROOT / "cifar.bin").open("wb") as out,
    ):
        for part in [f"data_batch_{i}" for i in range(1, 6)] + ["test_batch"]:
            out.write(
                archive.extractfile(
                    "cifar-10-batches-bin/" + part + ".bin"
                ).read()
            )
    with ProcessPoolExecutor(workers) as pool:
        for trial, n in [(cifar_trial, 60), (photo_trial, 200)]:
            for i in pool.map(trial, range(n)):
                if i % 10 == 0:
                    print(trial.__name__, i, flush=True)


if __name__ == "__main__":
    import sys

    if sys.argv[1] == "draw":
        drawings(int(sys.argv[2]))
    if sys.argv[1] == "photos":
        photos(int(sys.argv[2]))
