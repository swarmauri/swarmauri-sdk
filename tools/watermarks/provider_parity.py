"""Generate deterministic observations for before/after provider comparisons."""

from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image
from conditions import ATTACKS, combined
from independent import ROOT
from PIL import ImageOps
from zipfile import ZipFile
from io import BytesIO
from swarmauri_watermark_hybrid import HybridWatermark
from swarmauri_watermark_neural import NeuralWatermark
from swarmauri_watermark_visible import VisibleWatermark


def fixtures():
    rng = np.random.default_rng(145)
    for i in range(6):
        size = (320, 320) if i < 3 else (385, 333)
        im = Image.fromarray(
            rng.integers(15, 240, (36 + i * 7, 48, 3), dtype=np.uint8)
        ).resize(size)
        yield im
    with ZipFile(ROOT / "val2017.zip") as archive:
        names = sorted(n for n in archive.namelist() if n.endswith(".jpg"))
        for name in names[:10]:
            with Image.open(BytesIO(archive.read(name))) as im:
                yield ImageOps.fit(
                    im.convert("RGB"), (320, 320), Image.Resampling.LANCZOS
                )


def observations():
    output = {}
    for i, im in enumerate(fixtures()):
        for cls in (HybridWatermark, NeuralWatermark):
            codec = cls()
            payload = bytes([0, i, 255, 128, 32, 90])
            marked = codec.embed(im, payload)
            cases = [("unmarked", im), *combined(marked)]
            cases.extend(
                (name, attack.transform(marked)) for name, attack in ATTACKS.items()
            )
            reads = [
                (name, None if (v := codec.extract(view)) is None else v.hex())
                for name, view in cases
            ]
            output[f"{i}/{codec.type}"] = {
                "sha256": hashlib.sha256(marked.tobytes()).hexdigest(),
                "reads": reads,
            }
        for mode in ("corner", "background", "both"):
            for corner in (
                ["bottom_right"]
                if mode == "background"
                else ["top_left", "top_right", "bottom_left", "bottom_right"]
            ):
                marked = VisibleWatermark(mode=mode, corner=corner).apply(im, "PREVIEW")
                output[f"{i}/{mode}/{corner}"] = hashlib.sha256(
                    marked.tobytes()
                ).hexdigest()
    return output


if __name__ == "__main__":
    baseline = Path(__file__).parent / "evidence" / "provider-parity.json"
    expected = json.loads(baseline.read_text())
    actual = json.loads(json.dumps(observations()))
    changed = sorted(
        key
        for key in expected.keys() | actual.keys()
        if expected.get(key) != actual.get(key)
    )
    if changed:
        raise SystemExit(f"Changed outputs: {changed}")
    print(
        "Matched 32 invisible embeds, 672 extraction decisions and 144 visible renders."
    )
