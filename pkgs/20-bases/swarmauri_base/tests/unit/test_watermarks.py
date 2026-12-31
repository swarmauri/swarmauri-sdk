import pytest
from swarmauri_base.watermarks import WatermarkBase


class Echo(WatermarkBase[bytes]):
    def embed(self, image, payload):
        return payload

    def extract(self, image):
        return image or None


@pytest.mark.unit
def test_blind_detection():
    codec = Echo()
    assert codec.model_dump()["resource"] == "Watermark"
    assert codec.detect(b"hi") and not codec.detect(b"")
    assert Echo.model_validate_json(codec.model_dump_json()).type == "Echo"


@pytest.mark.unit
def test_shared_codec_is_abstract():
    from swarmauri_base.watermarks import DwtDctWatermarkBase

    assert issubclass(DwtDctWatermarkBase, WatermarkBase)
    assert DwtDctWatermarkBase.__abstractmethods__ == {"_delta", "_votes"}
    with pytest.raises(TypeError):
        DwtDctWatermarkBase()
