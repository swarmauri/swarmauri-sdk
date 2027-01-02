"""Visible text or alpha-aware logo rendering with Pillow."""

from functools import lru_cache
from typing import Literal
from PIL import Image, ImageDraw, ImageFont
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.watermarks import WatermarkEmbedderBase

Mark = str | Image.Image


@lru_cache(maxsize=32)
def _text(label: str, color: str, outline: str) -> Image.Image:
    """Rasterize once at high resolution, preserving antialiased edges."""
    if not label.strip() or len(label) > 128 or not label.isprintable():
        raise ValueError("Supply 1 to 128 printable characters")
    font = ImageFont.load_default(size=96)
    left, top, right, bottom = font.getbbox(label, stroke_width=5)
    stamp = Image.new("RGBA", (right - left, bottom - top))
    ImageDraw.Draw(stamp).text(
        (-left, -top),
        label,
        font=font,
        fill=color,
        stroke_width=5,
        stroke_fill=outline,
    )
    return stamp


def _fit(mark: Image.Image, span: int, opacity: float) -> Image.Image:
    """Scale the longest side and multiply the existing alpha channel."""
    size = tuple(max(1, round(n * span / max(mark.size))) for n in mark.size)
    stamp = mark.resize(size, Image.Resampling.LANCZOS)
    stamp.putalpha(stamp.getchannel("A").point(lambda a: round(a * opacity)))
    return stamp


@ComponentBase.register_type(WatermarkEmbedderBase, "VisibleWatermark")
class VisibleWatermark(WatermarkEmbedderBase[Image.Image]):
    """Paint a staggered pattern, one corner mark, or both on a copy."""

    type: Literal["VisibleWatermark"] = "VisibleWatermark"
    mode: Literal["background", "corner", "both"] = "corner"
    corner: Literal["top_left", "top_right", "bottom_left", "bottom_right"] = (
        "bottom_right"
    )
    background_opacity: float = Field(default=0.18, ge=0, le=1)
    corner_opacity: float = Field(default=0.85, ge=0, le=1)
    background_size: float = Field(default=0.30, ge=0.05, le=1)
    corner_size: float = Field(default=0.25, ge=0.05, le=1)
    margin: float = Field(default=0.04, ge=0, le=0.4)
    spacing: float = Field(default=0.12, ge=0.01, le=1)
    angle: float = Field(default=30, ge=-180, le=180)
    color: str = "white"
    outline: str = "black"

    def _stamp(self, mark: Mark) -> Image.Image:
        if isinstance(mark, str):
            return _text(mark, self.color, self.outline)
        if not isinstance(mark, Image.Image) or min(mark.size) < 1:
            raise ValueError("Expected text or a nonempty Pillow image")
        return mark.convert("RGBA")

    def embed(self, image: Image.Image, payload: bytes) -> Image.Image:
        """Render UTF-8 text through the common embedding interface."""
        return self.apply(image, payload.decode("utf-8"))

    def apply(
        self,
        image: Image.Image,
        mark: Mark,
        *,
        corner_mark: Mark | None = None,
    ) -> Image.Image:
        """Optionally supply a different mark for the corner in both mode."""
        if image.mode not in ("RGB", "RGBA") or min(image.size) < 1:
            raise ValueError("Expected a nonempty RGB or RGBA image")
        if corner_mark is not None and self.mode != "both":
            raise ValueError("corner_mark is only supported in both mode")
        result = image.convert("RGBA")
        source = self._stamp(mark)
        w, h = image.size
        unit = min(w, h)
        if self.mode in ("background", "both") and self.background_opacity:
            tile = _fit(
                source,
                max(1, round(self.background_size * unit)),
                self.background_opacity,
            )
            tile = tile.rotate(
                self.angle, resample=Image.Resampling.BICUBIC, expand=True
            )
            gap = max(1, round(self.spacing * unit))
            dx, dy = tile.width + gap, tile.height + gap
            for row, y in enumerate(range(0, h, dy)):
                for x in range(-(row % 2) * (dx // 2), w, dx):
                    result.alpha_composite(tile, (x, y))
        if self.mode in ("corner", "both") and self.corner_opacity:
            pad = min(round(self.margin * unit), (unit - 1) // 2)
            span = min(unit - 2 * pad, max(1, round(self.corner_size * unit)))
            logo = source if corner_mark is None else self._stamp(corner_mark)
            stamp = _fit(logo, span, self.corner_opacity)
            x = pad if self.corner.endswith("left") else w - pad - stamp.width
            y = (
                pad
                if self.corner.startswith("top")
                else h - pad - stamp.height
            )
            result.alpha_composite(stamp, (x, y))
        return result if image.mode == "RGBA" else result.convert("RGB")
