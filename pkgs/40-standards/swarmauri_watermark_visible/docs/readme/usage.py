from PIL import Image
from swarmauri_watermark_visible import VisibleWatermark

image = Image.new("RGB", (640, 480), "gray")
renderer = VisibleWatermark(
    mode="both",
    background_opacity=0.18,
    corner="bottom_right",
    corner_opacity=0.85,
)
marked = renderer.apply(image, "PREVIEW", corner_mark="Swarmauri")
print(marked.tobytes() != image.tobytes())
