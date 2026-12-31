"""Render the SDK's local cityscape fixture through all three modes."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from swarmauri_watermark_visible import VisibleWatermark


def render():
    folder = Path(__file__).resolve().parent
    root = folder.parents[1]
    fixture = root / "pkgs/30-standard-kernel/swarmauri_standard/tests/static"
    source = ImageOps.fit(
        Image.open(fixture / "cityscape.png").convert("RGB"),
        (448, 320),
        method=Image.Resampling.LANCZOS,
    )
    sheet = Image.new("RGB", (944, 780), "#f4f2ed")
    draw = ImageDraw.Draw(sheet)
    for i, (mode, label) in enumerate(
        [
            (None, "Original"),
            ("background", "Tiled  /  18%"),
            ("corner", "Corner  /  85%"),
            ("both", "Combined"),
        ]
    ):
        x = 16 + 464 * (i % 2)
        y = 10 + 382 * (i // 2)
        marked = (
            VisibleWatermark(mode=mode).apply(source, "SWARMAURI")
            if mode
            else source
        )
        draw.text(
            (x, y + 6),
            label,
            font=ImageFont.load_default(size=20),
            fill="#1d2e37",
        )
        sheet.paste(marked, (x, y + 38))
    sheet.save(folder / "evidence/visible-preview.png")


if __name__ == "__main__":
    render()
