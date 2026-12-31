"""Capture only local benchmark images in a disposable headless browser."""

import argparse
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from importlib.metadata import version

from PIL import Image
from playwright.sync_api import sync_playwright
from extended import CODECS, ROOT, images, digest


def capture(page, marked):
    tiles = []
    for image in marked:
        buf = BytesIO()
        image.save(buf, "PNG", compress_level=1)
        data = b64encode(buf.getvalue()).decode("ascii")
        tiles.append(
            f'<img src="data:image/png;base64,{data}" '
            'width="256" height="256">'
        )
    page.set_content(
        "<style>body{margin:0;display:grid;grid-template-columns:repeat(5,256px)}</style>"
        + "".join(tiles)
    )
    page.evaluate(
        "() => Promise.all([...document.images].map(i => i.decode()))"
    )
    raw = page.screenshot(type="png")
    shot = Image.open(BytesIO(raw)).convert("RGB")
    if shot.size != (1280, 1280):
        raise ValueError("Unexpected viewport")
    return [
        shot.crop((x, y, x + 256, y + 256))
        for y in range(0, 1280, 256)
        for x in range(0, 1280, 256)
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, default=ROOT / "extended-full")
    parser.add_argument("--channel", default="chrome")
    parser.add_argument("--count", type=int, default=5000)
    args = parser.parse_args()
    if not 25 <= args.count <= 5000 or args.count % 25:
        parser.error("Use a multiple of 25 through 5000")
    folder = args.cache / "browser"
    folder.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            channel=args.channel, headless=True, chromium_sandbox=True
        )
        page = browser.new_page(
            viewport={"width": 1280, "height": 1280},
            device_scale_factor=1,
            offline=True,
        )
        for i in range(0, args.count, 25):
            path = folder / f"{i:04}.json"
            if path.exists():
                continue
            inputs = list(images(25, i))
            data = {}
            for c in CODECS:
                ids = [
                    sha256(name.encode()).digest()[:6] for name, _ in inputs
                ]
                marked = [
                    c.embed(src, payload)
                    for (_, src), payload in zip(inputs, ids)
                ]
                shots = capture(page, marked)
                rows = []
                for (name, _), mark, shot in zip(
                    inputs, marked, shots, strict=True
                ):
                    found = c.extract(shot)
                    rows.append(
                        dict(
                            file=name,
                            marked=digest(mark),
                            capture=digest(shot),
                            found=found.hex() if found is not None else None,
                        )
                    )
                data[c.type] = rows
            tmp = path.with_suffix(".tmp")
            tmp.write_text(
                json.dumps(
                    dict(
                        start=i,
                        channel=args.channel,
                        browser=browser.version,
                        playwright=version("playwright"),
                        data=data,
                    )
                )
            )
            tmp.replace(path)
            if (i + 25) % 250 == 0:
                print(i + 25, flush=True)
        browser.close()


if __name__ == "__main__":
    main()
