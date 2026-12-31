"""Paired crop diagnostic on the first 250 COCO validation images."""

from io import BytesIO
import hashlib
from zipfile import ZipFile
from concurrent.futures import ProcessPoolExecutor
import json
from PIL import Image, ImageOps
from scoring import successes
from independent import CODECS, ROOT


def trial(name):
    with ZipFile(ROOT / "val2017.zip") as z:
        with Image.open(BytesIO(z.read(name))) as img:
            source = img.convert("RGB")
    payload = hashlib.sha256(name.encode()).digest()[:6]
    result = {"file": name}
    for c in CODECS:
        scores = {}
        for size in (352, 368, 512):
            clean = ImageOps.fit(
                source, (size, size), method=Image.Resampling.LANCZOS
            )
            im = c.embed(clean, payload)
            scores[f"original_{size}"] = c.extract(im) == payload
            for label, x in [("center", size // 8), ("offset", 27)]:
                cropped = im.crop((x, 0, x + size * 3 // 4, size))
                scores[f"{label}_{size * 3 // 4}"] = (
                    c.extract(cropped) == payload
                )
        result[c.type] = scores
    return result


if __name__ == "__main__":
    with ZipFile(ROOT / "val2017.zip") as z:
        names = sorted(n for n in z.namelist() if n.endswith(".jpg"))[:250]
    with ProcessPoolExecutor(3) as pool:
        rows = list(pool.map(trial, names, chunksize=5))
    (ROOT / "crop.json").write_text(json.dumps(rows))
    for c in CODECS:
        print(
            c.type,
            {
                k: successes(r[c.type][k] for r in rows)
                for k in rows[0][c.type]
            },
        )
