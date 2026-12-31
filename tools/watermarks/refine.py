"""Replay exactly the cases reaching the last fallback during development.

For a new study use full.py and browser_capture.py directly. This script
requires the specific pre-deblur cache and verifies the unchanged prefix.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path

from zipfile import ZipFile
from io import BytesIO
from PIL import Image, ImageOps
from independent import CODECS, ROOT
from swarmauri_watermark_hybrid import __file__ as package
from conditions import ATTACKS, combined


def digest(im):
    return sha256(im.tobytes()).hexdigest()


BATCH = 25

PREFIX = "65a33ed4978169d4c96fb679e0818ef48cbd05ca0024b4682b98c36c123f47b4"


def verify():
    source = (Path(package).parent / "HybridWatermark.py").read_bytes()
    prefix = source.split(
        b"        return self._deblur(gray) if extended else None"
    )[0]
    if sha256(prefix + b"        return None\r\n").hexdigest() != PREFIX:
        raise ValueError("Decoder prefix changed, run the whole study again")
    return {
        p.name: sha256(p.read_bytes()).hexdigest()
        for p in Path(package).parent.glob("*.py")
    }


def refine(job):
    root, start = job
    dest = root / "refined" / f"{start:04}.json"
    if dest.exists():
        return
    providers = verify()
    prior = json.loads((root / "invisible" / dest.name).read_text())
    if prior["providers"] != {**providers, "HybridWatermark.py": PREFIX}:
        raise ValueError("Unexpected provider version")
    inputs = []
    with ZipFile(ROOT / "val2017.zip") as z:
        for row in prior["data"][CODECS[0].type]:
            name = row["file"]
            with Image.open(BytesIO(z.read(name))) as im:
                inputs.append(
                    (
                        name,
                        ImageOps.fit(
                            im.convert("RGB"),
                            (320, 320),
                            method=Image.Resampling.LANCZOS,
                        ),
                    )
                )
    if prior["sha"] != [digest(src) for _, src in inputs]:
        raise ValueError("Source pixels changed")
    for c in CODECS:
        for (name, src), row in zip(
            inputs, prior["data"][c.type], strict=True
        ):
            if name != row["file"] or row["found"] != row["payload"]:
                raise ValueError("Unexpected native extraction")
            if not all(row["capacity"].values()):
                raise ValueError("Recheck payload capacity")
            # All controls here are 320 x 320 with geometry enabled.
            if not row["negative"]:
                row["negative"] = c._deblur(src.convert("L")) is not None
            missing = {k for k, v in row["attacks"].items() if v is None}
            row["retried"] = sorted(missing)
            if not missing:
                continue
            marked = c.embed(src, bytes.fromhex(row["payload"]))
            if digest(marked) != row["marked"]:
                raise ValueError("Marked pixels changed")
            views = {
                k: m.transform(marked)
                for k, m in ATTACKS.items()
                if k in missing
            }
            if missing - views.keys():
                views.update(combined(marked))
            for key in missing:
                decoded = c.extract(views[key])
                row["attacks"][key] = (
                    decoded.hex() if decoded is not None else None
                )
    prior["providers"] = providers
    tmp = dest.with_suffix(".tmp")
    tmp.write_text(json.dumps(prior, allow_nan=False))
    tmp.replace(dest)


def browser_misses(root):
    from browser_capture import capture, sync_playwright, images

    folder = root / "browser-refined"
    folder.mkdir(exist_ok=True)
    verify()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            channel="chrome", headless=True, chromium_sandbox=True
        )
        page = browser.new_page(
            viewport={"width": 1280, "height": 1280},
            device_scale_factor=1,
            offline=True,
        )
        for path in sorted((root / "browser").glob("*.json")):
            dest = folder / path.name
            if dest.exists():
                continue
            prior = json.loads(path.read_text())
            if prior["browser"] != browser.version:
                raise ValueError("Browser changed")
            for c in CODECS:
                rows = prior["data"][c.type]
                if all(row["found"] is not None for row in rows):
                    continue
                inputs = list(images(BATCH, prior["start"]))
                marks = [
                    c.embed(im, sha256(n.encode()).digest()[:6])
                    for n, im in inputs
                ]
                shots = capture(page, marks)
                for row, shot in zip(rows, shots, strict=True):
                    if digest(shot) != row["capture"]:
                        raise ValueError("Screenshot pixels changed")
                    if row["found"] is None:
                        decoded = c.extract(shot)
                        row["retried"] = True
                        row["found"] = (
                            decoded.hex() if decoded is not None else None
                        )
            dest.write_text(json.dumps(prior))
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, default=ROOT / "extended-full")
    parser.add_argument("--browser", action="store_true")
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.browser:
        browser_misses(args.cache)
    else:
        (args.cache / "refined").mkdir(exist_ok=True)
        jobs = [
            (args.cache, int(p.stem))
            for p in sorted((args.cache / "invisible").glob("*.json"))
            if not (args.cache / "refined" / p.name).exists()
        ]
        with ProcessPoolExecutor(args.workers) as pool:
            for i, _ in enumerate(pool.map(refine, jobs), 1):
                if i % 10 == 0:
                    print(i * BATCH, flush=True)
