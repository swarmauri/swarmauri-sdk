import pytest
from PIL import Image, ImageChops
from swarmauri_watermark_visible import VisibleWatermark
from swarmauri_core.watermarks import IWatermarkEmbedder

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "corner,xy",
    [
        ("top_left", (10, 10)),
        ("top_right", (170, 10)),
        ("bottom_left", (10, 70)),
        ("bottom_right", (170, 70)),
    ],
)
def test_corner_alpha(corner, xy):
    src = Image.new("RGB", (200, 100), "black")
    logo = Image.new("RGBA", (8, 8), (255, 0, 0, 128))
    codec = VisibleWatermark(
        corner=corner, margin=0.1, corner_size=0.2, corner_opacity=0.5
    )
    marked = codec.apply(src, logo)
    x, y = xy
    assert marked.getbbox() == (x, y, x + 20, y + 20)
    assert marked.getpixel(xy) == (64, 0, 0)
    assert src.getbbox() is None
    assert logo.getpixel((0, 0))[-1] == 128


def test_stacked():
    src = Image.new("RGB", (300, 180), "gray")
    logo = Image.new("RGBA", (32, 16), "red")
    bg = VisibleWatermark(mode="background").embed(src, b"SWARMAURI")
    assert ImageChops.difference(src, bg).getbbox()[2] > 250
    expected = VisibleWatermark().apply(bg, logo)
    actual = VisibleWatermark(mode="both").apply(
        src, "SWARMAURI", corner_mark=logo
    )
    assert actual.tobytes() == expected.tobytes()
    assert bg.tobytes() != actual.tobytes()


def test_transparent_input():
    src = Image.new("RGBA", (93, 257))
    codec = VisibleWatermark(
        mode="both", corner_opacity=0, background_opacity=0
    )
    assert codec.apply(src, "test").tobytes() == src.tobytes()
    stamped = VisibleWatermark().apply(src, "test")
    assert stamped.mode == src.mode
    assert stamped.getbbox()
    assert src.getbbox() is None


def test_resource_and_text():
    renderer = VisibleWatermark()
    assert isinstance(renderer, IWatermarkEmbedder)
    assert renderer.resource == "Watermark"
    assert (
        VisibleWatermark.model_validate_json(renderer.model_dump_json())
        == renderer
    )
    src = Image.new("RGB", (384, 128), "gray")
    assert (
        renderer.apply(src, "hello").tobytes()
        == renderer.embed(src, b"hello").tobytes()
    )
    with pytest.raises(ValueError):
        renderer.apply(src, " ")
    with pytest.raises(ValueError):
        renderer.apply(src, "test", corner_mark="other")
    with pytest.raises(ValueError):
        renderer.apply(src.convert("L"), "test")


@pytest.mark.parametrize(
    "config",
    [
        dict(mode="invalid"),
        dict(corner_opacity=2),
        dict(margin=-1),
        dict(angle=181),
    ],
)
def test_validation(config):
    with pytest.raises(ValueError):
        VisibleWatermark(**config)
